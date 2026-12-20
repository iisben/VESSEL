// Renders presets from a bank file, one job per line, for tools/presets/bench.py to measure.
//
//   PresetBench <bank.xml> < jobs.txt
//
// Job line (tab separated):  preset <TAB> out.f32 <TAB> seconds <TAB> mw <TAB> at <TAB> bpm <TAB> sets <TAB> notes
//   sets   id=value;id=value   (plain values, applied over the preset)
//   notes  at,len,note,vel;... (seconds, seconds, MIDI note, 0..1)
//   moves  optional ninth field: at,cc,value;... (seconds, CC number or 128 for channel pressure, 0..1)
// Output: interleaved stereo float32 at 48 kHz. Prints "ok <out> <render seconds> <clip count>" per job.
#include "PluginProcessor.h"
#include "Presets.h"
#include "dsp/Tables.h"
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace vessel;

namespace
{
constexpr double kSr = 48000.0;
constexpr int kBlock = 256;

std::vector<std::string> split (const std::string& s, char sep)
{
    std::vector<std::string> out;
    size_t a = 0;
    for (;;)
    {
        const size_t b = s.find (sep, a);
        out.push_back (s.substr (a, b == std::string::npos ? b : b - a));
        if (b == std::string::npos) break;
        a = b + 1;
    }
    return out;
}

float presetValue (const FactoryPreset& p, int pid)
{
    float v = spec (pid).def;
    for (auto [id, x] : p.values) if (id == pid) v = x;
    return v;
}

struct FixedTempo : juce::AudioPlayHead
{
    double bpm = 120.0;
    juce::Optional<PositionInfo> getPosition() const override
    {
        PositionInfo i;
        i.setBpm (bpm);
        i.setIsPlaying (false);
        return i;
    }
};
} // namespace

int main (int argc, char** argv)
{
    juce::ScopedJuceInitialiser_GUI gui;
    if (argc < 2) { std::cerr << "usage: PresetBench <bank.xml> < jobs.txt\n"; return 2; }
    vessel::dsp::setTablesFolder (juce::File (VESSEL_TABLES_DIR));
    auto xml = juce::XmlDocument::parse (juce::File::getCurrentWorkingDirectory().getChildFile (juce::String (argv[1])));
    if (xml == nullptr) { std::cerr << "cannot parse " << argv[1] << "\n"; return 2; }
    juce::StringArray errors;
    const auto bank = PresetBank::fromXml (*xml, &errors);
    for (auto& e : errors) std::cerr << "BANK ERROR " << e << "\n";
    if (! errors.isEmpty()) return 3;

    std::string line;
    while (std::getline (std::cin, line))
    {
        if (line.empty()) continue;
        const auto f = split (line, '\t');
        if (f.size() < 8) { std::cerr << "bad job: " << line << "\n"; return 2; }
        const FactoryPreset* preset = nullptr;
        for (auto& p : bank.all()) if (p.name == juce::String::fromUTF8 (f[0].c_str())) preset = &p;
        if (preset == nullptr) { std::cerr << "no preset " << f[0] << "\n"; return 2; }

        FixedTempo tempo;
        tempo.bpm = std::stod (f[5]);
        auto proc = std::make_unique<VesselProcessor>();
        proc->setPlayConfigDetails (2, 2, kSr, kBlock);
        proc->setPlayHead (&tempo);
        proc->applyPreset (*preset);
        bool conv = presetValue (*preset, conv_on) > 0.5f;
        for (auto& s : split (f[6], ';'))
        {
            const auto kv = split (s, '=');
            if (kv.size() != 2) continue;
            const int pid = pidForId (juce::String (kv[0]));
            if (pid < 0) { std::cerr << "no parameter " << kv[0] << "\n"; return 2; }
            proc->param (pid)->setValueNotifyingHost (proc->param (pid)->convertTo0to1 (std::stof (kv[1])));
            if (pid == conv_on) conv = std::stof (kv[1]) > 0.5f;
        }
        proc->prepareToPlay (kSr, kBlock);
        proc->setQaDeterministicSeed (0x5EED2027u);
        if (conv) juce::Thread::sleep (180);

        struct Ev { int at; juce::MidiMessage m; };
        std::vector<Ev> evs;
        for (auto& ns : split (f[7], ';'))
        {
            const auto v = split (ns, ',');
            if (v.size() != 4) continue;
            const double at = std::stod (v[0]), len = std::stod (v[1]);
            const int note = std::stoi (v[2]);
            evs.push_back ({ (int) std::lround (at * kSr), juce::MidiMessage::noteOn (1, note, std::stof (v[3])) });
            evs.push_back ({ (int) std::lround ((at + len) * kSr), juce::MidiMessage::noteOff (1, note) });
        }
        if (f.size() > 8)
            for (auto& cs : split (f[8], ';'))
            {
                const auto v = split (cs, ',');
                if (v.size() != 3) continue;
                const int cc = std::stoi (v[1]), value = juce::jlimit (0, 127, juce::roundToInt (127.0f * std::stof (v[2])));
                evs.push_back ({ (int) std::lround (std::stod (v[0]) * kSr),
                                 cc == 128 ? juce::MidiMessage::channelPressureChange (1, value) : juce::MidiMessage::controllerEvent (1, cc, value) });
            }
        const int total = (int) std::lround (std::stod (f[2]) * kSr);
        const float mw = std::stof (f[3]), at = std::stof (f[4]);
        std::vector<float> out ((size_t) total * 2);
        juce::AudioBuffer<float> buf (2, kBlock);
        for (int pos = 0; pos < (int) (0.5 * kSr); pos += kBlock)   // half a second of silence: every smoother at rest, as when played
        {
            juce::MidiBuffer none;
            buf.setSize (2, kBlock, false, false, true);
            buf.clear();
            proc->processBlock (buf, none);
        }
        proc->telemetry.clipCount.store (0);
        const double t0 = juce::Time::getMillisecondCounterHiRes();
        for (int pos = 0; pos < total; pos += kBlock)
        {
            const int n = std::min (kBlock, total - pos);
            juce::MidiBuffer midi;
            if (pos == 0)
            {
                midi.addEvent (juce::MidiMessage::controllerEvent (1, 1, juce::roundToInt (127.0f * mw)), 0);
                midi.addEvent (juce::MidiMessage::channelPressureChange (1, juce::roundToInt (127.0f * at)), 0);
            }
            for (auto& e : evs) if (e.at >= pos && e.at < pos + n) midi.addEvent (e.m, e.at - pos);
            buf.setSize (2, n, false, false, true);
            buf.clear();
            proc->processBlock (buf, midi);
            for (int i = 0; i < n; ++i)
            {
                out[(size_t) (pos + i) * 2]     = buf.getSample (0, i);
                out[(size_t) (pos + i) * 2 + 1] = buf.getSample (1, i);
            }
        }
        const double secs = (juce::Time::getMillisecondCounterHiRes() - t0) * 0.001;
        std::ofstream os (f[1], std::ios::binary);
        os.write (reinterpret_cast<const char*> (out.data()), (std::streamsize) (out.size() * sizeof (float)));
        std::cout << "ok\t" << f[1] << "\t" << secs << "\t" << proc->telemetry.clipCount.load() << "\n" << std::flush;
        proc->setPlayHead (nullptr);
    }
    return 0;
}

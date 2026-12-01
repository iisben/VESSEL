// VesselAudit: offline render + measurement of the complete engine (VesselProcessor, headless).
//
//   VesselAudit [--out <dir>] [--label <name>] [--only <section>]
//
// Every section renders test notes to 32-bit float WAV files and prints one CSV row per measurement:
//   METRIC,<section>,<test>,<metric>,<value>,<unit>
// Run it on two builds and diff the rows (tools/audit_diff.py).
//
// Sections: alias drive filter gain presets smooth env rate state
#include "PluginProcessor.h"
#include "Presets.h"
#include "dsp/Tables.h"

#include <juce_audio_formats/juce_audio_formats.h>

#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdio>
#include <filesystem>
#include <functional>
#include <memory>
#include <string>
#include <vector>

using namespace vessel;
namespace stdfs = std::filesystem;

namespace
{
using Buf = std::vector<float>;
constexpr double kTau = 6.283185307179586;
std::string gOut = "build/audit", gOnly, gBank;

double dB (double x) { return 20.0 * std::log10 (std::max (std::abs (x), 1.0e-12)); }
double hz (double note) { return 440.0 * std::exp2 ((note - 69.0) / 12.0); }
void row (const char* sec, const std::string& test, const char* metric, double v, const char* unit)
{
    std::printf ("METRIC,%s,%s,%s,%.3f,%s\n", sec, test.c_str(), metric, v, unit);
    std::fflush (stdout);
}

//============================================================================== offline render
struct Ev { double t; int type; int note; float vel; };   // type 1 on, 0 off, 2 all-notes-off, 3 all-sound-off
struct Out { Buf l, r; double sr = 48000.0; int clips = 0; };

struct Rig
{
    std::unique_ptr<VesselProcessor> p = std::make_unique<VesselProcessor>();
    double sr; int latency = 0;
    explicit Rig (double rate = 48000.0) : sr (rate) { clean(); }

    void set (int pid, float plain) { auto* q = p->param (pid); q->setValueNotifyingHost (q->convertTo0to1 (plain)); }

    /** Dry single oscillator: every module off, drift and velocity scaling off, filters off. */
    void clean()
    {
        for (int i = 0; i < NUM_PARAMS; ++i) p->param (i)->setValueNotifyingHost (p->param (i)->getDefaultValue());
        for (int pid : { sub_on, drone_on, noise_on, gran_on, tube_on, bias_on, crush_on, vhs_on, flt_on, envf_on, unmask_on,
                         form_on, res_on, z_on, conv_on, verb_on, haas_on, ott_on, mono_on, duck_on, exc_on, clip_on, fm_on })
            set (pid, 0.0f);
        set (wt_level, 0.55f); set (wt_morph, 2.0f / 7.0f); set (wt_pw, 0.5f); set (wt_pwm, 0.0f); set (wt_drift, 0.0f);
        set (vel_amp, 0.0f); set (amp_a, 5.0f); set (amp_d, 400.0f); set (amp_s, 1.0f); set (amp_r, 50.0f);
        set (flt_env, 0.0f); set (flt_key, 0.0f);
    }
    /** Factory defaults (the Init sound a user hears), with the random sources silenced so runs compare. */
    void init()
    {
        for (int i = 0; i < NUM_PARAMS; ++i) p->param (i)->setValueNotifyingHost (p->param (i)->getDefaultValue());
    }

    Out render (double seconds, const std::vector<Ev>& evs, int block = 128,
                const std::function<void (double)>& automate = {}, bool prepare = true)
    {
        if (prepare)
        {
            p->setPlayConfigDetails (2, 2, sr, block);
            p->prepareToPlay (sr, block);
            p->setQaDeterministicSeed (1234u);
            if (p->param (conv_on)->getValue() > 0.5f) juce::Thread::sleep (140);   // the impulse response loads on another thread
            p->telemetry.clipCount.store (0);
            latency = p->getLatencySamples();
        }
        Out o; o.sr = sr;
        const int total = (int) std::lround (seconds * sr);
        o.l.reserve ((size_t) total); o.r.reserve ((size_t) total);
        juce::AudioBuffer<float> b (2, block);
        for (int pos = 0; pos < total; pos += block)
        {
            const int n = std::min (block, total - pos);
            juce::AudioBuffer<float> sub (b.getArrayOfWritePointers(), 2, n);
            sub.clear();
            juce::MidiBuffer m;
            for (auto& e : evs)
            {
                const int at = (int) std::lround (e.t * sr);
                if (at < pos || at >= pos + n) continue;
                if (e.type == 1) m.addEvent (juce::MidiMessage::noteOn (1, e.note, e.vel), at - pos);
                else if (e.type == 0) m.addEvent (juce::MidiMessage::noteOff (1, e.note), at - pos);
                else if (e.type == 2) m.addEvent (juce::MidiMessage::allNotesOff (1), at - pos);
                else m.addEvent (juce::MidiMessage::allSoundOff (1), at - pos);
            }
            if (automate) automate ((double) pos / sr);
            p->processBlock (sub, m);
            o.l.insert (o.l.end(), sub.getReadPointer (0), sub.getReadPointer (0) + n);
            o.r.insert (o.r.end(), sub.getReadPointer (1), sub.getReadPointer (1) + n);
        }
        o.clips = (int) p->telemetry.clipCount.load();
        return o;
    }
};

void wav (const std::string& name, const Out& o)
{
    stdfs::create_directories (gOut);
    const juce::File f = juce::File::getCurrentWorkingDirectory().getChildFile (juce::String (gOut + "/" + name + ".wav"));
    f.deleteFile();
    juce::WavAudioFormat fmt;
    std::unique_ptr<juce::OutputStream> os (f.createOutputStream());
    if (os == nullptr) return;
    auto opts = juce::AudioFormatWriterOptions().withSampleRate (o.sr).withNumChannels (2).withBitsPerSample (32)
                    .withSampleFormat (juce::AudioFormatWriterOptions::SampleFormat::floatingPoint);
    if (auto w = fmt.createWriterFor (os, opts))
    {
        const float* ch[2] { o.l.data(), o.r.data() };
        w->writeFromFloatArrays (ch, 2, (int) o.l.size());
    }
}

//============================================================================== analysis
void fft (std::vector<std::complex<double>>& a)
{
    const size_t n = a.size();
    for (size_t i = 1, j = 0; i < n; ++i)
    {
        size_t bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) std::swap (a[i], a[j]);
    }
    for (size_t len = 2; len <= n; len <<= 1)
    {
        std::vector<std::complex<double>> tw (len / 2);
        for (size_t k = 0; k < len / 2; ++k) tw[k] = std::polar (1.0, -kTau * (double) k / (double) len);
        for (size_t i = 0; i < n; i += len)
            for (size_t k = 0; k < len / 2; ++k)
            {
                const auto u = a[i + k], v = a[i + k + len / 2] * tw[k];
                a[i + k] = u + v; a[i + k + len / 2] = u - v;
            }
    }
}
/** Power spectrum, 7-term Blackman-Harris (sidelobes below -180 dB). */
std::vector<double> power (const Buf& x, size_t from, size_t N)
{
    static const double c[7] { 0.27105140069342, 0.43329793923448, 0.21812299954311, 0.06592544638803, 0.01081174209837, 0.00077658482522, 0.00001388721735 };
    std::vector<std::complex<double>> a (N);
    for (size_t i = 0; i < N; ++i)
    {
        double w = 0.0, s = 1.0;
        for (int k = 0; k < 7; ++k, s = -s) w += s * c[k] * std::cos (kTau * k * (double) i / (double) N);
        a[i] = (from + i < x.size() ? (double) x[from + i] : 0.0) * w;
    }
    fft (a);
    std::vector<double> p (N / 2);
    for (size_t i = 0; i < N / 2; ++i) p[i] = std::norm (a[i]);
    return p;
}
struct Alias { double worst, total, worstLow; };
/** Everything that is not a harmonic of f0, 25 Hz to 20 kHz. worst: strongest single component re strongest harmonic.
    total: all inharmonic energy re all energy. worstLow: the same as worst, only below 10 kHz (where it is audible). */
Alias alias (const Out& o, double f0, double from)
{
    const size_t N = 65536;
    const auto p = power (o.l, (size_t) (from * o.sr), N);
    const double bin = o.sr / (double) N;
    double hMax = 1e-30, aMax = 1e-30, aLow = 1e-30, aSum = 1e-30, sum = 1e-30;
    for (size_t i = (size_t) (25.0 / bin); i < N / 2; ++i)
    {
        const double f = (double) i * bin;
        if (f > 20000.0) break;
        const double k = std::round (f / f0);
        const bool harm = k >= 1.0 && std::abs (f - k * f0) < 10.0 * bin + 3.0e-5 * f;
        sum += p[i];
        if (harm) hMax = std::max (hMax, p[i]);
        else { aMax = std::max (aMax, p[i]); aSum += p[i]; if (f < 10000.0) aLow = std::max (aLow, p[i]); }
    }
    return { 10.0 * std::log10 (aMax / hMax), 10.0 * std::log10 (aSum / sum), 10.0 * std::log10 (aLow / hMax) };
}
/** Energy above fc re total, dB (how bright / fizzy). */
double hfRatio (const Out& o, double fc, double from)
{
    const size_t N = 65536;
    const auto p = power (o.l, (size_t) (from * o.sr), N);
    double hi = 1e-30, all = 1e-30;
    for (size_t i = 2; i < N / 2; ++i)
    {
        const double f = (double) i * o.sr / (double) N;
        if (f < 20.0 || f > 20000.0) continue;
        all += p[i]; if (f >= fc) hi += p[i];
    }
    return 10.0 * std::log10 (hi / all);
}
double peak (const Buf& x, size_t a = 0, size_t b = SIZE_MAX)
{
    double m = 0.0;
    for (size_t i = a; i < std::min (b, x.size()); ++i) m = std::max (m, (double) std::abs (x[i]));
    return m;
}
double peak (const Out& o, double t0 = 0.0, double t1 = 1.0e9)
{
    const auto a = (size_t) (t0 * o.sr), b = (size_t) std::min (t1 * o.sr, 1.0e12);
    return std::max (peak (o.l, a, b), peak (o.r, a, b));
}
double rms (const Buf& x, size_t a, size_t b)
{
    double s = 0.0; b = std::min (b, x.size());
    for (size_t i = a; i < b; ++i) s += (double) x[i] * x[i];
    return std::sqrt (s / (double) std::max<size_t> (1, b - a));
}
double rms (const Out& o, double t0, double t1) { return rms (o.l, (size_t) (t0 * o.sr), (size_t) (t1 * o.sr)); }
/** DC over a whole number of cycles, Hann weighted. */
double dc (const Out& o, double t0, double t1)
{
    const auto a = (size_t) (t0 * o.sr), b = std::min ((size_t) (t1 * o.sr), o.l.size());
    double s = 0.0, w = 0.0;
    for (size_t i = a; i < b; ++i) { const double h = 0.5 - 0.5 * std::cos (kTau * (double) (i - a) / (double) (b - a)); s += h * o.l[i]; w += h; }
    return s / std::max (w, 1.0);
}
Buf biquadChain (const Buf& x, double sr, double fc, bool hp, int stages)
{
    Buf y = x;
    const double w = kTau * fc / sr, cs = std::cos (w), al = std::sin (w) / (2.0 * 0.70710678);
    const double b1 = hp ? -(1.0 + cs) : 1.0 - cs, b0 = hp ? 0.5 * (1.0 + cs) : 0.5 * (1.0 - cs), a0 = 1.0 + al;
    for (int s = 0; s < stages; ++s)
    {
        double x1 = 0, x2 = 0, y1 = 0, y2 = 0;
        for (auto& v : y)
        {
            const double in = v, out = (b0 * in + b1 * x1 + b0 * x2 + 2.0 * cs * y1 - (1.0 - al) * y2) / a0;
            x2 = x1; x1 = in; y2 = y1; y1 = out; v = (float) out;
        }
    }
    return y;
}
/** Click energy: peak of the 6 kHz high-passed signal in [t0, t1] re the signal's own peak. */
double click (const Out& o, double t0, double t1, double fc = 6000.0)
{
    const auto h = biquadChain (o.l, o.sr, fc, true, 3);
    return dB (peak (h, (size_t) (t0 * o.sr), (size_t) (t1 * o.sr)) / std::max (peak (o), 1.0e-9));
}
/** Subsonic thump (< 16 Hz) peak re signal peak. */
double thump (const Out& o, double t0, double t1)
{
    const auto h = biquadChain (o.l, o.sr, 16.0, false, 2);
    return dB (peak (h, (size_t) (t0 * o.sr), (size_t) (t1 * o.sr)) / std::max (peak (o), 1.0e-9));
}
bool want (const char* s) { return gOnly.empty() || gOnly == s; }
std::vector<Ev> hold (int note, double off = 1.0e9) { return { { 0.05, 1, note, 0.8f }, { off, 0, note, 0.0f } }; }
std::vector<Ev> chord (std::initializer_list<int> notes, double t = 0.05, float vel = 0.9f)
{
    std::vector<Ev> e; for (int n : notes) e.push_back ({ t, 1, n, vel }); return e;
}
const char* noteName (int n) { switch (n) { case 36: return "C2"; case 48: return "C3"; case 60: return "C4"; case 72: return "C5"; case 84: return "C6"; case 96: return "C7"; case 108: return "C8"; } return "?"; }

void aliasRows (const char* sec, const std::string& t, const Out& o, int note)
{
    const auto a = alias (o, hz (note), 0.5);
    row (sec, t, "alias_worst", a.worst, "dBc");
    row (sec, t, "alias_below_10k", a.worstLow, "dBc");
    row (sec, t, "alias_total", a.total, "dB");
}

//============================================================================== sections
void secAlias()
{
    struct W { const char* n; float morph, pw; } ws[] { { "saw", 2.0f / 7, 0.5f }, { "square", 3.0f / 7, 0.5f }, { "saw_pw20", 2.0f / 7, 0.2f }, { "grit", 1.0f, 0.5f } };
    for (auto& w : ws)
        for (int note : { 48, 72, 84, 96, 108 })
        {
            Rig r; r.set (wt_morph, w.morph); r.set (wt_pw, w.pw);
            const auto o = r.render (2.2, hold (note));
            aliasRows ("alias", std::string (w.n) + "_" + noteName (note), o, note);
        }
    for (int note : { 60, 84 })
    {
        Rig r; r.set (wt_morph, 0.0f); r.set (fm_on, 1.0f); r.set (fm_ratio, 5.0f); r.set (fm_index, 0.6f);
        const auto o = r.render (2.2, hold (note)); aliasRows ("alias", std::string ("fm_2to1_") + noteName (note), o, note);
    }
    {   // the listening sweep: one saw gliding C2 -> C9 (exponential glide)
        Rig r; r.set (voice_mode, 2.0f); r.set (glide, 2000.0f);
        const auto o = r.render (9.0, { { 0.05, 1, 36, 0.8f }, { 0.5, 1, 120, 0.8f } }, 64);
        wav ("01_saw_sweep", o);
        row ("alias", "saw_sweep", "peak", dB (peak (o)), "dBFS");
    }
    {   // the same range measured: every minor third from C2 to C8 held still, so the harmonics can be masked exactly
        double w = -300, wl = -300, wt = -300; int at = 0;
        for (int note = 36; note <= 108; note += 3)
        {
            Rig r; const auto a = alias (r.render (2.0, hold (note)), hz (note), 0.5);
            if (a.worst > w) { w = a.worst; at = note; }
            wl = std::max (wl, a.worstLow); wt = std::max (wt, a.total);
        }
        row ("alias", "saw_scale_C2_C8", "alias_worst", w, "dBc"); row ("alias", "saw_scale_C2_C8", "worst_note", at, "midi");
        row ("alias", "saw_scale_C2_C8", "alias_below_10k", wl, "dBc"); row ("alias", "saw_scale_C2_C8", "alias_total", wt, "dB");
    }
    {   // organic drift must move the signal, not colour it: deepest half-octave dip re the same saw without it
        std::vector<double> ref;
        for (float amt : { 0.0f, 0.1f, 0.2f, 0.4f, 0.66f })
        {
            Rig r; r.set (v2_organic_amt, amt); const auto o = r.render (4.0, hold (36));
            const auto p = power (o.l, 48000, 131072); const double bin = o.sr / 131072.0;
            std::vector<double> b; double dip = 0.0;
            for (double f = 250.0; f < 10000.0; f *= 1.41421356)
            { double s = 1e-30; for (auto i = (size_t) (f / bin); i < (size_t) (f * 1.41421356 / bin); ++i) s += p[i]; b.push_back (10.0 * std::log10 (s)); }
            if (ref.empty()) ref = b;
            for (size_t i = 0; i < b.size(); ++i) dip = std::min (dip, b[i] - ref[i]);
            if (amt > 0.0f) row ("alias", "organic_amt" + std::to_string ((int) std::lround (amt * 100)), "deepest_dip", dip, "dB");
        }
    }
    for (int note : { 48, 72, 96 })
    {   // sub stack with square-ish shape and full weight
        Rig r; r.set (wt_on, 0.0f); r.set (sub_on, 1.0f); r.set (sub1_shape, 1.0f); r.set (sub2_shape, 0.5f); r.set (sub_weight, 1.0f); r.set (sub_send, 0.0f);
        const auto o = r.render (2.2, hold (note));
        const auto a = alias (o, hz (note) * 0.5, 0.5);
        row ("alias", std::string ("sub_shaped_") + noteName (note), "alias_worst", a.worst, "dBc");
    }
}

void secDrive()
{
    for (int note : { 48, 72, 84, 96 })
    {
        { Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 0.0f); r.set (flt_a_cut, 18000.0f); r.set (flt_b_cut, 18000.0f); r.set (flt_a_res, 0.0f); r.set (flt_b_res, 0.0f); r.set (flt_drive, 1.0f);
          aliasRows ("drive", std::string ("ladder_open_drive100_") + noteName (note), r.render (2.2, hold (note)), note); }
        { Rig r; r.set (flt_on, 1.0f); r.set (flt_a_cut, 1800.0f); r.set (flt_b_cut, 5000.0f); r.set (flt_a_res, 0.7f); r.set (flt_b_res, 0.4f); r.set (flt_drive, 0.8f);
          aliasRows ("drive", std::string ("ladder_reso_drive80_") + noteName (note), r.render (2.2, hold (note)), note); }
        for (int mode = 0; mode < 3; ++mode)
            for (float d : { 0.3f, 0.6f, 1.0f })
            {
                Rig r; r.set (tube_on, 1.0f); r.set (tube_mode, (float) mode); r.set (tube_drive, d); r.set (tube_bias, 0.15f);
                const std::string t = "tube" + std::to_string (mode) + "_drive" + std::to_string ((int) (d * 100)) + "_" + noteName (note);
                const auto o = r.render (2.2, hold (note));
                aliasRows ("drive", t, o, note);
                row ("drive", t, "hf_above_8k", hfRatio (o, 8000.0, 0.5), "dB");
                row ("drive", t, "peak", dB (peak (o)), "dBFS");
                if (note == 48 && d == 1.0f) wav ("02_tube_mode" + std::to_string (mode) + "_full", o);
            }
        { Rig r; r.set (bias_on, 1.0f); r.set (bias_sat, 1.0f); r.set (bias_amount, 0.3f);
          aliasRows ("drive", std::string ("bias_sat100_") + noteName (note), r.render (2.2, hold (note)), note); }
        { Rig r; r.set (exc_on, 1.0f); r.set (exc_amount, 1.0f); r.set (exc_harm, 1.0f);
          aliasRows ("drive", std::string ("exciter100_") + noteName (note), r.render (2.2, hold (note)), note); }
        for (float g : { 6.0f, 12.0f })
        {
            Rig r; r.set (clip_on, 1.0f); r.set (out_gain, g); r.set (wt_level, 1.0f);
            const auto o = r.render (2.2, hold (note));
            const std::string t = "clipper_plus" + std::to_string ((int) g) + "dB_" + noteName (note);
            aliasRows ("drive", t, o, note);
            row ("drive", t, "hf_above_8k", hfRatio (o, 8000.0, 0.5), "dB");
        }
        { Rig r; r.set (v2_out_cut, 6000.0f); r.set (v2_out_res, 0.6f); r.set (wt_level, 1.0f);
          aliasRows ("drive", std::string ("master_filter_res60_") + noteName (note), r.render (2.2, hold (note)), note); }
        { Rig r; r.set (envf_on, 1.0f); r.set (envf_cut, 4000.0f); r.set (envf_res, 0.8f);
          const auto o = r.render (2.2, hold (note));   // 80 % is past its designed self-oscillation point (k > 2 from 77 %): the whistle is not aliasing
          row ("drive", std::string ("follower_selfosc_res80_") + noteName (note), "whistle", alias (o, hz (note), 0.5).worst, "dBc"); }
        { Rig r; r.set (envf_on, 1.0f); r.set (envf_cut, 4000.0f); r.set (envf_res, 0.7f);
          aliasRows ("drive", std::string ("follower_res70_") + noteName (note), r.render (2.2, hold (note)), note); }
        { Rig r; r.set (unmask_on, 1.0f); r.set (sub_on, 1.0f); r.set (sub_send, 0.0f); r.set (sub1_level, 0.8f); r.set (sub2_level, 0.0f);
          const auto o = r.render (2.2, hold (note)); const auto a = alias (o, hz (note) * 0.5, 0.5);
          row ("drive", std::string ("unmask_") + noteName (note), "alias_worst", a.worst, "dBc"); }
    }
    for (float d : { 0.0f, 0.3f, 0.6f, 1.0f })
        for (int mode = 0; mode < 3; ++mode)
        {   // a dark chord (four saws through 600 Hz ladders) into the tube: all energy above 5 kHz is made by the distortion
            Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 0.0f); r.set (flt_a_cut, 600.0f); r.set (flt_b_cut, 900.0f); r.set (flt_a_res, 0.0f); r.set (flt_b_res, 0.0f); r.set (flt_drive, 0.0f);
            r.set (tube_on, d > 0.0f ? 1.0f : 0.0f); r.set (tube_mode, (float) mode); r.set (tube_drive, d);
            const auto o = r.render (2.2, chord ({ 48, 55, 60, 64 }));
            row ("drive", "dark_chord_tube" + std::to_string (mode) + "_drive" + std::to_string ((int) std::lround (d * 100)), "hf_above_5k", hfRatio (o, 5000.0, 0.5), "dB");
        }
    for (float g : { 2.0f, 4.0f, 6.0f, 9.0f })
    {   // four sines pushed into the output clipper: nothing above 2.1 kHz exists until it clips
        auto cfg = [] (Rig& r) { r.set (wt_morph, 0.0f); r.set (wt_level, 1.0f); };
        Rig q; cfg (q); const double pk = dB (peak (q.render (2.2, chord ({ 60, 64, 67, 71 })), 0.3));
        Rig r; cfg (r); r.set (clip_on, 1.0f); r.set (out_gain, (float) (-0.3 - pk) + g);
        const auto o = r.render (2.2, chord ({ 60, 64, 67, 71 }));
        const std::string t = "sine_chord_clip_plus" + std::to_string ((int) g);
        row ("drive", t, "hf_above_3k", hfRatio (o, 3000.0, 0.5), "dB"); row ("drive", t, "peak", dB (peak (o, 0.3)), "dBFS"); row ("drive", t, "rms", dB (rms (o, 0.5, 2.0)), "dBFS");
    }
    {   // square through a hard clip: how much of the harshness is the clip itself (sine in, +6 dB over the ceiling)
        Rig r; r.set (clip_on, 1.0f); r.set (wt_morph, 0.0f); r.set (wt_level, 1.0f); r.set (out_gain, 12.0f);
        const auto o = r.render (2.2, hold (48)); wav ("03_sine_into_clipper", o);
        row ("drive", "sine_into_clipper_C3", "hf_above_2k", hfRatio (o, 2000.0, 0.5), "dB");
    }
}

void secFilter()
{
    {   // resonant sweep, 20 Hz .. 20 kHz, saw, both ladders
        Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 2.0f); r.set (flt_a_res, 0.95f); r.set (flt_drive, 0.3f);
        const auto o = r.render (6.0, hold (36), 64, [&] (double t) { r.p->param (flt_a_cut)->setValueNotifyingHost ((float) std::clamp (std::abs (t / 3.0 - 1.0), 0.0, 1.0)); });
        wav ("04_resonant_sweep", o);
        row ("filter", "reso_sweep", "peak", dB (peak (o)), "dBFS");
        bool ok = true; for (float v : o.l) ok = ok && std::isfinite (v);
        row ("filter", "reso_sweep", "finite", ok ? 1 : 0, "bool");
        double jump = 0; for (size_t i = 2; i < o.l.size(); ++i) jump = std::max (jump, (double) std::abs (o.l[i] - 2 * o.l[i - 1] + o.l[i - 2]));
        row ("filter", "reso_sweep", "max_2nd_diff", dB (jump), "dBFS");
    }
    for (float res : { 0.0f, 0.35f, 0.7f, 0.9f, 0.95f, 1.0f })
    {   // level as resonance rises: is the filter run hotter by resonance?
        Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 2.0f); r.set (flt_a_cut, 1200.0f); r.set (flt_a_res, res); r.set (flt_drive, 0.0f);
        const auto o = r.render (2.2, hold (48));
        const std::string t = "res" + std::to_string ((int) std::lround (res * 100));
        row ("filter", t, "peak", dB (peak (o, 0.5)), "dBFS");
        row ("filter", t, "rms", dB (rms (o, 0.5, 2.0)), "dBFS");
        row ("filter", t, "dc", dB (dc (o, 0.6, 2.1)), "dBFS");
        const auto a = alias (o, hz (48), 0.5);
        row ("filter", t, "inharmonic", a.worst, "dBc");
    }
    for (float drive : { 0.0f, 0.4f, 0.8f, 1.0f })
        for (float res : { 0.35f, 0.5f, 0.7f })
        {   // does drive push the resonance into self-oscillation? Quiet 65 Hz sine, so anything above 900 Hz is the filter whistling
            Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 2.0f); r.set (flt_a_cut, 1800.0f); r.set (flt_a_res, res); r.set (flt_drive, drive);
            r.set (wt_morph, 0.0f); r.set (wt_level, 0.02f);
            const auto o = r.render (2.2, hold (36));
            const auto h = biquadChain (o.l, o.sr, 900.0, true, 3);
            const auto lo = biquadChain (o.l, o.sr, 200.0, false, 3);
            row ("filter", "whistle_drive" + std::to_string ((int) std::lround (drive * 100)) + "_res" + std::to_string ((int) std::lround (res * 100)),
                 "whistle_re_note", dB (rms (h, 48000, 96000) / std::max (rms (lo, 48000, 96000), 1e-9)), "dB");
        }
    for (float drive : { 0.0f, 0.25f, 0.5f, 0.75f, 1.0f })
    {   // the sound a player hears: saw C4 through a resonant, driven ladder
        Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 2.0f); r.set (flt_a_cut, 1800.0f); r.set (flt_a_res, 0.6f); r.set (flt_drive, drive);
        const auto o = r.render (2.2, hold (60));
        const std::string t = "driven_saw_res60_drive" + std::to_string ((int) std::lround (drive * 100));
        row ("filter", t, "rms", dB (rms (o, 0.5, 2.0)), "dBFS"); row ("filter", t, "hf_above_3k", hfRatio (o, 3000.0, 0.5), "dB");
        row ("filter", t, "inharmonic", alias (o, hz (60), 0.5).worst, "dBc");
    }
    for (double sr : { 44100.0, 48000.0, 96000.0 })
        for (float cut : { 1000.0f, 8000.0f, 16000.0f })
        {   // self-oscillation pitch (cents) after a short ping
            Rig r (sr); r.set (flt_on, 1.0f); r.set (flt_route, 2.0f); r.set (flt_a_cut, cut); r.set (flt_a_res, 1.0f); r.set (flt_drive, 0.0f); r.set (wt_level, 0.02f);
            const auto o = r.render (2.2, hold (36));
            const size_t N = 65536; const auto p = power (o.l, (size_t) (0.5 * sr), N);
            size_t best = 1; for (size_t i = (size_t) (0.4 * cut * N / sr); i < std::min (N / 2, (size_t) (1.3 * cut * N / sr)); ++i) if (p[i] > p[best]) best = i;
            row ("filter", "selfosc_" + std::to_string ((int) cut) + "_" + std::to_string ((int) sr), "cents", 1200.0 * std::log2 ((double) best * sr / (double) N / cut), "ct");
        }
}

void secGain()
{
    struct C { const char* n; std::vector<int> notes; } cs[] { { "1note", { 48 } }, { "4note", { 48, 55, 60, 64 } }, { "8note", { 36, 43, 48, 52, 55, 60, 64, 67 } },
                                                               { "16note", { 36, 40, 43, 47, 48, 52, 55, 59, 60, 64, 67, 71, 72, 76, 79, 83 } } };
    for (auto& c : cs)
        for (int mode = 0; mode < 2; ++mode)
        {   // clean saw stack, and the Init patch; clipper off so the true level is visible
            Rig r; if (mode == 1) r.init();
            r.set (clip_on, 0.0f); r.set (amp_a, 1.0f);
            std::vector<Ev> e; for (int n : c.notes) e.push_back ({ 0.05, 1, n, 1.0f });
            const auto o = r.render (2.0, e);
            const std::string t = std::string (mode ? "init_" : "saw_") + c.n;
            const double on = peak (o, 0.0, 0.10), st = peak (o, 0.5, 2.0);
            row ("gain", t, "onset_peak", dB (on), "dBFS");
            row ("gain", t, "steady_peak", dB (st), "dBFS");
            row ("gain", t, "onset_overshoot", dB (on / std::max (st, 1e-9)), "dB");
            Rig q; if (mode == 1) q.init();
            q.set (clip_on, 1.0f); q.set (amp_a, 1.0f);
            const auto oc = q.render (2.0, e);
            row ("gain", t, "clipped_samples", oc.clips, "n");
            if (c.notes.size() >= 8) wav ("05_chord_" + t, oc);
        }
    {   // held note, then 7 more: how far and how fast does the first note duck?
        Rig r; r.set (wt_morph, 0.0f); r.set (amp_a, 1.0f);
        auto e = chord ({ 60 }); for (int n : { 72, 76, 79, 83, 84, 88, 91 }) e.push_back ({ 1.0, 1, n, 0.9f });
        const auto o = r.render (2.0, e);
        auto h = biquadChain (o.l, o.sr, 300.0, false, 3);
        Out f { h, h, o.sr, 0 };
        row ("gain", "held_note_under_chord", "duck", dB (rms (f, 1.2, 1.8) / rms (f, 0.4, 0.9)), "dB");
        row ("gain", "held_note_under_chord", "duck_after_25ms", dB (rms (f, 1.02, 1.035) / rms (f, 0.4, 0.9)), "dB");
    }
}

void secPresets()
{
    std::vector<FactoryPreset> bank;
    if (gBank.empty()) bank = PresetBank::factory().all();
    else
    {
        auto xml = juce::XmlDocument::parse (juce::File::getCurrentWorkingDirectory().getChildFile (juce::String (gBank)));
        if (xml == nullptr) { std::fprintf (stderr, "cannot parse %s\n", gBank.c_str()); return; }
        bank = PresetBank::fromXml (*xml).all();
    }
    int hot = 0, n = 0; double worst = -200, sumPk = 0; long clips = 0; std::vector<double> over, hf; double addHf = 0.0, lvl = 0.0; int nHot = 0;
    for (auto& pr : bank)
    {
        Rig r; r.p->applyPreset (pr);
        const float ceiling = r.p->param (clip_ceiling)->convertFrom0to1 (r.p->param (clip_ceiling)->getValue());
        r.set (clip_on, 0.0f);
        const auto e = chord ({ 48, 55, 60, 64 }, 0.05, 1.0f);
        const auto o = r.render (3.0, e, 512);
        const double pk = dB (std::max (peak (o.l), peak (o.r)));
        Rig q; q.p->applyPreset (pr);
        const auto oc = q.render (3.0, e, 512);
        ++n; sumPk += pk; if (pk > ceiling) ++hot; worst = std::max (worst, pk); clips += oc.clips; over.push_back (pk);
        const double h = hfRatio (oc, 8000.0, 1.0); hf.push_back (h);
        lvl += dB (rms (oc, 0.5, 3.0));
        if (pk > ceiling)
        {   // harsh part of what the clipper adds: clipped minus unclipped, above 3 kHz, re the patch
            const int lag = q.latency - r.latency;
            Buf d (o.l.size());
            for (size_t i = 0; i < d.size(); ++i) { const auto j = (long) i + lag; d[i] = (j >= 0 && j < (long) oc.l.size()) ? oc.l[(size_t) j] - o.l[i] : 0.0f; }
            const auto h3 = biquadChain (d, 48000.0, 3000.0, true, 2);
            const double res = dB (rms (h3, 2400, h3.size() - 4800) / std::max (rms (o.l, 2400, h3.size() - 4800), 1e-9));
            addHf += std::pow (10.0, res / 10.0); ++nHot;
            std::printf ("CLIPRES,%s,%.2f,%.2f\n", pr.name.toRawUTF8(), pk, res);
        }
        std::printf ("PRESET,%s,%.2f,%d,%.2f,%.5f,%.2f\n", pr.name.toRawUTF8(), pk, oc.clips, h, dc (oc, 1.0, 3.0), dB (rms (oc, 0.5, 3.0)));
    }
    std::sort (over.begin(), over.end()); std::sort (hf.begin(), hf.end());
    row ("presets", "bank_4note_chord", "count", n, "n");
    row ("presets", "bank_4note_chord", "over_ceiling", hot, "n");
    row ("presets", "bank_4note_chord", "preclip_peak_mean", sumPk / n, "dBFS");
    row ("presets", "bank_4note_chord", "preclip_peak_median", over[over.size() / 2], "dBFS");
    row ("presets", "bank_4note_chord", "preclip_peak_worst", worst, "dBFS");
    row ("presets", "bank_4note_chord", "clipped_samples", (double) clips, "n");
    row ("presets", "bank_4note_chord", "rms_mean", lvl / n, "dBFS");
    row ("presets", "bank_4note_chord", "clip_residual_above3k_mean_of_hot", 10.0 * std::log10 (addHf / std::max (1, nHot)), "dB");
    row ("presets", "bank_4note_chord", "hf_above_8k_median", hf[hf.size() / 2], "dB");
}

void secSmooth()
{
    struct S { const char* n; int pid; float lo, hi; std::function<void (Rig&)> cfg; };
    auto filt = [] (Rig& r) { r.set (flt_on, 1.0f); r.set (flt_a_cut, 800.0f); r.set (flt_b_cut, 2000.0f); r.set (flt_drive, 0.0f); r.set (flt_a_res, 0.5f); };
    std::vector<S> tests {
        { "cutoff_jump", flt_a_cut, 300.0f, 6000.0f, filt },
        { "res_jump", flt_a_res, 0.0f, 0.9f, filt },
        { "drive_jump", flt_drive, 0.0f, 1.0f, filt },
        { "out_gain_jump", out_gain, -18.0f, 0.0f, [] (Rig&) {} },
        { "wt_level_jump", wt_level, 0.1f, 0.9f, [] (Rig&) {} },
        { "wt_fine_jump", wt_fine, -100.0f, 100.0f, [] (Rig&) {} },
        { "tube_drive_jump", tube_drive, 0.1f, 0.9f, [] (Rig& r) { r.set (tube_on, 1.0f); } },
        { "master_cut_jump", v2_out_cut, 400.0f, 8000.0f, [] (Rig& r) { r.set (v2_out_cut, 8000.0f); } },
        { "master_cut_to_open", v2_out_cut, 2000.0f, 20000.0f, [] (Rig&) {} },
        { "master_res_jump", v2_out_res, 0.0f, 0.6f, [] (Rig& r) { r.set (v2_out_cut, 3000.0f); } },
        { "follower_cut_jump", envf_cut, 300.0f, 4000.0f, [] (Rig& r) { r.set (envf_on, 1.0f); r.set (envf_depth, 0.0f); } },
        { "formant_vowel_jump", form_vowel, 0.0f, 4.0f, [] (Rig& r) { r.set (form_on, 1.0f); } },
        { "unmask_depth_jump", unmask_depth, 0.0f, 24.0f, [] (Rig& r) { r.set (unmask_on, 1.0f); r.set (sub_on, 1.0f); r.set (sub_send, 0.0f); } },
        { "z_depth_jump", z_depth, -1.0f, 1.0f, [] (Rig& r) { r.set (z_on, 1.0f); } },
    };
    for (auto& t : tests)
    {   // 130 Hz sine under a square-wave automation (worst case a host can send), jumps every 250 ms
        Rig r; r.set (wt_morph, 0.0f); t.cfg (r); r.set (t.pid, t.lo);
        const auto o = r.render (3.0, hold (48), 64, [&] (double s) { if (s > 0.5) r.set (t.pid, std::fmod (s, 0.5) < 0.25 ? t.lo : t.hi); });
        row ("smooth", t.n, "zipper_6k", click (o, 0.4, 2.9), "dB");
        double held = -300.0;   // the same measurement with the control parked at either end: its own harmonics, not zipper
        for (float v : { t.lo, t.hi }) { Rig q; q.set (wt_morph, 0.0f); t.cfg (q); q.set (t.pid, v); held = std::max (held, click (q.render (2.0, hold (48), 64), 0.5, 1.9)); }
        row ("smooth", t.n, "parked_6k", held, "dB");
    }
    {   // continuous movers: nothing is automated, the module modulates itself
        struct M { const char* n; std::function<void (Rig&)> cfg; } ms[] {
            { "organic_drift", [] (Rig& r) { r.set (v2_organic_amt, 0.66f); } },
            { "vhs", [] (Rig& r) { r.set (vhs_on, 1.0f); r.set (vhs_age, 0.0f); } },
            { "follower_env", [] (Rig& r) { r.set (envf_on, 1.0f); r.set (envf_cut, 200.0f); r.set (envf_depth, 0.8f); r.set (envf_attack, 0.5f); r.set (envf_release, 20.0f); } },
            { "unmask_env", [] (Rig& r) { r.set (unmask_on, 1.0f); r.set (unmask_depth, 24.0f); r.set (unmask_release, 10.0f); r.set (sub_on, 1.0f); r.set (sub_send, 0.0f); } } };
        for (auto& m : ms)
        {
            Rig r; r.set (wt_morph, 0.0f); m.cfg (r);
            const auto o = r.render (4.0, hold (72));
            row ("smooth", std::string ("self_") + m.n, "sidebands_6k", click (o, 0.5, 3.9), "dB");
        }
        // organic drift at 4 kHz: delay steps show as broadband noise around the tone
        Rig r; r.set (wt_morph, 0.0f); r.set (v2_organic_amt, 0.66f);
        const auto o = r.render (4.0, hold (108));
        const auto a = power (o.l, (size_t) (1.0 * o.sr), 65536);
        const double bin = o.sr / 65536.0; double tone = 1e-30, side = 1e-30;
        for (size_t i = (size_t) (300 / bin); i < (size_t) (20000 / bin); ++i) { const double f = i * bin; if (std::abs (f - hz (108)) < 80.0) tone = std::max (tone, a[i]); else if (std::abs (f - hz (108)) > 400.0) side = std::max (side, a[i]); }
        row ("smooth", "self_organic_drift_C8", "sidebands", 10 * std::log10 (side / tone), "dBc");
    }
}

void secEnv()
{
    for (float att : { 0.5f, 1.0f, 3.0f, 10.0f })
    {
        Rig r; r.set (wt_morph, 0.0f); r.set (amp_a, att); r.set (amp_r, 5.0f);
        const auto o = r.render (1.2, { { 0.1, 1, 36, 0.9f }, { 0.7, 0, 36, 0.f } });
        const std::string t = "sine65_attack" + std::to_string (att).substr (0, 4);
        row ("env", t, "attack_click", click (o, 0.09, 0.2), "dB");
        const double pk = peak (o, 0.3, 0.6); (void) pk;
    }
    for (float rel : { 5.0f, 20.0f, 100.0f })
    {
        Rig r; r.set (wt_morph, 0.0f); r.set (amp_a, 10.0f); r.set (amp_r, rel);
        double w = -200; for (double off : { 0.700, 0.7031, 0.7073, 0.7112 })
        {   const auto o = r.render (1.4, { { 0.1, 1, 36, 0.9f }, { off, 0, 36, 0.f } }); w = std::max (w, click (o, off - 0.005, off + 0.3)); }
        row ("env", "sine65_release" + std::to_string ((int) rel), "release_click_worst_phase", w, "dB");
    }
    {   // asymmetric ladder: DC made by the filter, gated by the amp envelope, becomes a thump
        Rig r; r.set (flt_on, 1.0f); r.set (flt_drive, 0.8f); r.set (flt_a_cut, 3000.0f); r.set (flt_a_res, 0.5f); r.set (amp_a, 2.0f); r.set (amp_r, 20.0f); r.set (wt_morph, 0.35f);
        const auto o = r.render (1.6, { { 0.1, 1, 48, 0.9f }, { 0.8, 0, 48, 0.f } });
        wav ("06_fast_env_ladder", o);
        row ("env", "driven_ladder", "thump_on", thump (o, 0.05, 0.6), "dB");
        row ("env", "driven_ladder", "thump_off", thump (o, 0.8, 1.5), "dB");
        row ("env", "driven_ladder", "dc_sustain", dB (dc (o, 0.4, 0.8)), "dBFS");
    }
    {   // fast filter envelope plucks
        Rig r; r.set (flt_on, 1.0f); r.set (flt_route, 0.0f); r.set (flt_a_cut, 120.0f); r.set (flt_b_cut, 2000.0f); r.set (flt_a_res, 0.8f); r.set (flt_env, 0.9f);
        r.set (fenv_a, 0.5f); r.set (fenv_d, 40.0f); r.set (fenv_s, 0.0f); r.set (amp_a, 0.5f); r.set (amp_d, 80.0f); r.set (amp_s, 0.0f); r.set (amp_r, 5.0f);
        std::vector<Ev> e; for (int i = 0; i < 16; ++i) { e.push_back ({ 0.1 + i * 0.125, 1, 36 + (i % 4) * 7, 1.0f }); e.push_back ({ 0.16 + i * 0.125, 0, 36 + (i % 4) * 7, 0.f }); }
        const auto o = r.render (2.4, e); wav ("07_fast_plucks", o);
        row ("env", "fast_plucks", "peak", dB (peak (o)), "dBFS");
    }
    {   // re-strike the same held note, sine: 4 ms fade then restart
        Rig r; r.set (wt_morph, 0.0f); r.set (amp_a, 3.0f); r.set (amp_r, 400.0f);
        std::vector<Ev> e; for (int i = 0; i < 8; ++i) { e.push_back ({ 0.1 + i * 0.17, 1, 36, 0.9f }); e.push_back ({ 0.2 + i * 0.17, 0, 36, 0.f }); }
        const auto o = r.render (2.0, e); row ("env", "restrike_sine65", "click", click (o, 0.25, 1.6), "dB");
    }
    {   // steal: 24 sines over 16 voices
        Rig r; r.set (wt_morph, 0.0f); r.set (amp_a, 3.0f); r.set (amp_r, 2000.0f);
        std::vector<Ev> e; for (int i = 0; i < 24; ++i) e.push_back ({ 0.1 + i * 0.06, 1, 36 + i, 0.9f });
        const auto o = r.render (2.0, e); wav ("08_voice_steal", o); row ("env", "steal_24_over_16", "click", click (o, 1.0, 1.6), "dB");
    }
    {   // mono (non-legato) and legato lines
        for (int mode : { 1, 2 })
        { Rig r; r.set (wt_morph, 0.0f); r.set (voice_mode, (float) mode); r.set (amp_a, 3.0f);
          std::vector<Ev> e; for (int i = 0; i < 8; ++i) { e.push_back ({ 0.1 + i * 0.15, 1, 36 + i, 0.9f }); e.push_back ({ 0.28 + i * 0.15, 0, 36 + i, 0.f }); }
          const auto o = r.render (1.6, e); row ("env", mode == 1 ? "mono_line" : "legato_line", "click", click (o, 0.2, 1.2), "dB"); }
    }
    {   // CC123 (every DAW sends it on stop)
        double w = -200; Rig r; r.set (wt_morph, 0.0f); r.set (amp_r, 300.0f);
        for (double t : { 0.500, 0.5031, 0.5073 }) { const auto o = r.render (1.0, { { 0.1, 1, 48, 0.9f }, { t, 2, 0, 0.f } }); w = std::max (w, click (o, t - 0.002, t + 0.05)); if (t == 0.5031) wav ("09_all_notes_off", o); }
        row ("env", "all_notes_off_cc123", "click_worst_phase", w, "dB");
        w = -200; double tail = -200;
        for (double t : { 0.500, 0.5031, 0.5073 }) { const auto o = r.render (1.0, { { 0.1, 1, 48, 0.9f }, { t, 3, 0, 0.f } }); w = std::max (w, click (o, t - 0.002, t + 0.05)); tail = std::max (tail, dB (peak (o, t + 0.03, 1.0))); }
        row ("env", "all_sound_off_cc120", "click_worst_phase", w, "dB"); row ("env", "all_sound_off_cc120", "level_after_30ms", tail, "dBFS");
    }
    {   // envelope curve: time from note-on to 90 %, and note-off to -60 dB, at three rates
        for (double sr : { 44100.0, 48000.0, 96000.0, 192000.0 })
        {
            Rig r (sr); r.set (amp_a, 100.0f); r.set (amp_r, 500.0f); r.set (wt_morph, 0.0f);
            const auto o = r.render (2.4, { { 0.1, 1, 84, 0.9f }, { 1.0, 0, 84, 0.f } });
            const double top = rms (o, 0.6, 0.9); double t90 = 0, t60 = 0;
            for (double t = 0.1; t < 0.6; t += 0.001) if (rms (o, t, t + 0.004) > 0.9 * top) { t90 = t + 0.002 - 0.1; break; }
            for (double t = 1.0; t < 2.3; t += 0.001) if (rms (o, t, t + 0.004) < 0.001 * top) { t60 = t + 0.002 - 1.0; break; }
            row ("env", "curve_" + std::to_string ((int) sr), "attack100_to_90pct", 1000 * t90, "ms");
            row ("env", "curve_" + std::to_string ((int) sr), "release500_to_-60dB", 1000 * t60, "ms");
        }
    }
}

void secRate()
{
    for (double sr : { 44100.0, 48000.0, 88200.0, 96000.0, 192000.0 })
    {
        const auto s = std::to_string ((int) sr);
        { Rig r (sr); r.set (flt_on, 1.0f); r.set (flt_a_cut, 1500.0f); r.set (flt_b_cut, 4000.0f); r.set (flt_a_res, 0.5f); r.set (flt_drive, 0.5f); r.set (tube_on, 1.0f); r.set (tube_drive, 0.5f);
          const auto o = r.render (2.2, hold (48)); row ("rate", "driven_patch_" + s, "rms", dB (rms (o, 0.6, 1.1)), "dBFS"); row ("rate", "driven_patch_" + s, "hf_above_4k", hfRatio (o, 4000.0, 0.5), "dB"); }
        { Rig r (sr); r.set (v2_out_cut, 2000.0f); r.set (v2_out_res, 0.3f);
          const auto o = r.render (2.2, hold (48)); row ("rate", "master_filter_" + s, "rms", dB (rms (o, 0.6, 1.1)), "dBFS"); row ("rate", "master_filter_" + s, "hf_above_4k", hfRatio (o, 4000.0, 0.5), "dB"); }
        { Rig r (sr); r.init(); r.set (noise_on, 0.0f);
          const auto o = r.render (2.2, hold (48)); row ("rate", "init_" + s, "rms", dB (rms (o, 0.6, 1.1)), "dBFS"); }
    }
}

void secState()
{
    {   // note B alone vs note B after a loud, resonant note A has fully died: the difference is leftover state
        auto cfg = [] (Rig& r) { r.set (flt_on, 1.0f); r.set (flt_drive, 0.8f); r.set (flt_a_res, 0.8f); r.set (flt_a_cut, 900.0f); r.set (amp_r, 20.0f); r.set (voice_mode, 1.0f); };
        Rig a; cfg (a); const auto oa = a.render (2.0, { { 1.0, 1, 48, 0.9f } });
        Rig b; cfg (b); const auto ob = b.render (2.0, { { 0.05, 1, 36, 1.0f }, { 0.5, 0, 36, 0.f }, { 1.0, 1, 48, 0.9f } });
        double d = 0; for (size_t i = (size_t) (1.0 * 48000); i < oa.l.size(); ++i) d = std::max (d, (double) std::abs (oa.l[i] - ob.l[i]));
        row ("state", "note_after_note", "residual", dB (d / peak (oa)), "dB");
    }
    {   // retrigger inside the release: does note 2 start from the same place as note 1?
        Rig r; r.set (flt_on, 1.0f); r.set (flt_a_res, 0.8f); r.set (flt_a_cut, 600.0f); r.set (voice_mode, 1.0f); r.set (amp_r, 1000.0f); r.set (amp_a, 1.0f);
        const auto o = r.render (1.6, { { 0.1, 1, 36, 0.9f }, { 0.4, 0, 36, 0.f }, { 0.6, 1, 36, 0.9f } });
        row ("state", "retrigger_in_release", "click", click (o, 0.598, 0.62), "dB");
    }
    for (auto& t : std::vector<std::pair<const char*, std::function<void (Rig&)>>> {
             { "osc_saw", [] (Rig&) {} }, { "pulse", [] (Rig& r) { r.set (wt_morph, 6.0f / 7.0f); } },
             { "tube_bias1", [] (Rig& r) { r.set (tube_on, 1.0f); r.set (tube_bias, 1.0f); r.set (tube_drive, 0.8f); } },
             { "follower", [] (Rig& r) { r.set (envf_on, 1.0f); r.set (envf_res, 0.9f); r.set (envf_cut, 1500.0f); } },
             { "master_res", [] (Rig& r) { r.set (v2_out_cut, 1500.0f); r.set (v2_out_res, 0.8f); } } })
    {
        Rig r; t.second (r); const auto o = r.render (3.0, hold (48));
        row ("state", std::string ("dc_") + t.first, "dc", dB (dc (o, 1.0, 3.0)), "dBFS");
    }
    {   // tail: level, subnormals, CPU
        Rig r; r.init(); r.set (drone_on, 0.0f); r.set (noise_on, 0.0f); r.set (verb_decay, 1.0f);
        const auto t0 = juce::Time::getMillisecondCounterHiRes();
        const auto o = r.render (20.0, { { 0.1, 1, 48, 0.9f }, { 0.5, 0, 48, 0.f } }, 512);
        long sub = 0; for (float v : o.l) if (std::fpclassify (v) == FP_SUBNORMAL) ++sub;
        row ("state", "init_tail", "level_at_19s", dB (rms (o, 19.0, 20.0)), "dBFS");
        row ("state", "init_tail", "subnormal_samples", (double) sub, "n");
        row ("state", "init_tail", "cpu_20s", juce::Time::getMillisecondCounterHiRes() - t0, "ms");
    }
    {   // CPU: 16 voices of the Init patch
        Rig r; r.init();
        std::vector<Ev> e; for (int i = 0; i < 16; ++i) e.push_back ({ 0.05, 1, 40 + i * 3, 0.9f });
        r.render (0.5, e, 512);
        const auto t0 = juce::Time::getMillisecondCounterHiRes();
        r.render (4.0, {}, 512, {}, false);
        row ("state", "cpu_16_voices", "percent_realtime", (juce::Time::getMillisecondCounterHiRes() - t0) / 40.0, "%");
    }
}
} // namespace

int main (int argc, char** argv)
{
    juce::ScopedJuceInitialiser_GUI init;
    for (int i = 1; i + 1 < argc; i += 2)
    {
        if (std::string (argv[i]) == "--out") gOut = argv[i + 1];
        if (std::string (argv[i]) == "--only") gOnly = argv[i + 1];
        if (std::string (argv[i]) == "--bank") gBank = argv[i + 1];   // presets section: this bank instead of the built-in ones
    }
#ifdef VESSEL_TABLES_DIR
    vessel::dsp::setTablesFolder (juce::File (VESSEL_TABLES_DIR));   // no bundle: without this, presets fall back to the built-in table
#endif
    if (want ("alias"))   secAlias();
    if (want ("drive"))   secDrive();
    if (want ("filter"))  secFilter();
    if (want ("gain"))    secGain();
    if (want ("presets")) secPresets();
    if (want ("smooth"))  secSmooth();
    if (want ("env"))     secEnv();
    if (want ("rate"))    secRate();
    if (want ("state"))   secState();
    return 0;
}

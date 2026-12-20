// macOS offline AU probe. Run the exact local bundle without scanning or
// modifying the system registry. See docs/airwindows.md for the build command.
#import <AudioToolbox/AudioToolbox.h>
#import <Cocoa/Cocoa.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <dlfcn.h>
#include <time.h>
#include <string>

static void check (OSStatus code, const char* operation)
{
    if (code == noErr) return;
    std::fprintf (stderr, "%s failed (%d)\n", operation, (int) code);
    std::exit (1);
}

static void chooseProgram (AudioUnit unit, CFStringRef name)
{
    CFArrayRef programs = nullptr;
    UInt32 size = sizeof (programs);
    check (AudioUnitGetProperty (unit, kAudioUnitProperty_FactoryPresets, kAudioUnitScope_Global,
                                 0, &programs, &size), "List presets");
    const AUPreset* selected = nullptr;
    for (CFIndex i = 0; i < CFArrayGetCount (programs); ++i)
    {
        const auto* p = (const AUPreset*) CFArrayGetValueAtIndex (programs, i);
        if (CFEqual (p->presetName, name)) { selected = p; break; }
    }
    if (selected == nullptr)
    {
        std::fprintf (stderr, "Unknown VESSEL preset\n");
        CFRelease (programs);
        std::exit (2);
    }
    check (AudioUnitSetProperty (unit, kAudioUnitProperty_PresentPreset, kAudioUnitScope_Global,
                                 0, selected, sizeof (AUPreset)), "Load preset");
    CFRelease (programs);
}

static int measure (AudioUnit unit, bool pressure, double rate)
{
    AudioStreamBasicDescription format {};
    UInt32 size = sizeof (format);
    check (AudioUnitGetProperty (unit, kAudioUnitProperty_StreamFormat, kAudioUnitScope_Output,
                                 0, &format, &size), "Stream format");
    if (rate > 0.0)
    {
        format.mSampleRate = rate;
        check (AudioUnitSetProperty (unit, kAudioUnitProperty_StreamFormat, kAudioUnitScope_Output,
                                     0, &format, size), "Set rate");
    }
    constexpr auto flagsNeeded = kAudioFormatFlagIsFloat | kAudioFormatFlagIsNonInterleaved;
    if (format.mChannelsPerFrame != 2 || format.mBytesPerFrame != sizeof (float)
        || (format.mFormatFlags & flagsNeeded) != flagsNeeded || format.mSampleRate <= 0.0)
        return 3;

    constexpr int frames = 64, blocks = 4096;
    UInt32 maximum = frames;
    check (AudioUnitSetProperty (unit, kAudioUnitProperty_MaximumFramesPerSlice, kAudioUnitScope_Global,
                                 0, &maximum, sizeof (maximum)), "Block size");
    check (AudioUnitInitialize (unit), "Initialize");
    const double budget = 1.0e6 * frames / format.mSampleRate;
    AudioTimeStamp stamp {};
    stamp.mFlags = kAudioTimeStampSampleTimeValid;
    float peak = 0.0f, audio[2][frames] {};
    struct { UInt32 count; AudioBuffer data[2]; } buffers {};
    std::array<double, blocks> wall {}, cpu {};
    int misses = 0, cpuMisses = 0;

    for (int i = -128; i < blocks; ++i)
    {
        stamp.mSampleTime = (i + 128) * frames;
        AudioUnitRenderActionFlags flags = 0;
        buffers.count = 2;
        for (int c = 0; c < 2; ++c) buffers.data[c] = { 1, sizeof (audio[c]), audio[c] };
        const auto start = std::chrono::steady_clock::now();
        const auto threadStart = clock_gettime_nsec_np (CLOCK_THREAD_CPUTIME_ID);
        // Keep 16 voices busy. Replace a chord every 256 blocks while
        // delivering per-key pressure at 16 distinct offsets per block.
        if (pressure && i >= 0)
        {
            if (i % 256 == 0)
            {
                for (int k = 0; k < 16; ++k)
                {
                    if (i > 0)
                        check (MusicDeviceMIDIEvent (unit, 0x80, 36 + 2 * k + ((i / 256 - 1) & 1), 0, 0), "Release");
                    check (MusicDeviceMIDIEvent (unit, 0x90, 36 + 2 * k + ((i / 256) & 1), 112, 0), "Strike");
                }
            }
            for (int k = 0; k < 16; ++k)
                check (MusicDeviceMIDIEvent (unit, 0xa0, 36 + 2 * k + ((i / 256) & 1),
                                              (i + 3 * k) & 127, 4 * k + 1), "Aftertouch");
        }
        // Default test overlaps full-velocity six-note chords.
        if (! pressure && i >= 0 && i % 120 == 0 && i < 3600)
            for (int note : { 36, 43, 48, 51, 55, 60 })
                check (MusicDeviceMIDIEvent (unit, 0x90, note + (i / 120 % 4) * 2, 127, 0), "Note on");
        if (! pressure && i >= 240 && i % 120 == 63 && i < 3840)
            for (int note : { 36, 43, 48, 51, 55, 60 })
                check (MusicDeviceMIDIEvent (unit, 0x80, note + ((i / 120 - 2) % 4) * 2, 0, 0), "Note off");
        check (AudioUnitRender (unit, &flags, &stamp, 0, frames, (AudioBufferList*) &buffers), "Render");
        const auto threadEnd = clock_gettime_nsec_np (CLOCK_THREAD_CPUTIME_ID);
        const auto end = std::chrono::steady_clock::now();
        if (i >= 0)
        {
            wall[i] = std::chrono::duration<double, std::micro> (end - start).count();
            cpu[i] = (threadEnd - threadStart) * 0.001;
            misses += wall[i] > budget;
            cpuMisses += cpu[i] > budget;
        }
        for (const auto& channel : audio)
            for (float x : channel)
            {
                if (! std::isfinite (x)) return 4;
                peak = std::max (peak, std::abs (x));
            }
    }
    const double cpuAtWorst = cpu[std::max_element (wall.begin(), wall.end()) - wall.begin()];
    std::sort (cpu.begin(), cpu.end());
    std::sort (wall.begin(), wall.end());
    std::printf ("%.0f Hz, %d x %d, budget %.1f us, peak %.3f dBFS\n", format.mSampleRate,
                 blocks, frames, budget, 20.0 * std::log10 (peak));
    std::printf ("Wall median/p99/max %.1f/%.1f/%.1f us, over %d, CPU in longest block %.1f us\n",
                 wall[blocks / 2], wall[blocks * 99 / 100], wall.back(), misses, cpuAtWorst);
    std::printf ("Thread median/p99/max %.1f/%.1f/%.1f us, over %d\n",
                 cpu[blocks / 2], cpu[blocks * 99 / 100], cpu.back(), cpuMisses);
    check (AudioUnitUninitialize (unit), "Uninitialize");
    // Elapsed time in a normal-priority offline process is diagnostic only.
    return peak > 0.0001f && peak <= 1.0f ? 0 : 5;
}

int main (int argc, char** argv)
{
    @autoreleasepool
    {
        if (argc < 3 || argc > 5 || (argc == 5 && std::string (argv[4]) != "--pressure"))
        {
            std::fprintf (stderr, "Usage: VesselAUTime /absolute/path/VESSEL.component 'Tuned Rain' [sampleRate [--pressure]]\n");
            return 1;
        }
        [NSApplication sharedApplication];
        NSBundle* bundle = [NSBundle bundleWithPath:[NSString stringWithUTF8String:argv[1]]];
        NSDictionary* info = [[bundle objectForInfoDictionaryKey:@"AudioComponents"] firstObject];
        if (! [info[@"factoryFunction"] isEqualToString:@"VESSELAUFactory"] || ! [bundle load]) return 6;
        auto lib = dlopen ([[bundle executablePath] fileSystemRepresentation], RTLD_NOW | RTLD_LOCAL);
        if (! lib) return 7;
        const auto factory = (AudioComponentFactoryFunction) dlsym (lib, "VESSELAUFactory");
        if (! factory) return 8;
        AudioComponentDescription desc { 'aumu', 'Vssl', 'Vsla', 0, 0 };
        auto component = AudioComponentRegister (&desc, CFSTR("iisben: VESSEL"),
                                                  [info[@"version"] unsignedIntValue], factory);
        if (! component) return 9;
        AudioUnit unit = nullptr;
        check (AudioComponentInstanceNew (component, &unit), "Create instance");
        std::printf ("%s · %s\n", [bundle.infoDictionary[@"CFBundleShortVersionString"] UTF8String], argv[2]);
        chooseProgram (unit, (__bridge CFStringRef) [NSString stringWithUTF8String:argv[2]]);
        const int status = measure (unit, argc == 5, argc >= 4 ? std::atof (argv[3]) : 0.0);
        check (AudioComponentInstanceDispose (unit), "Dispose instance");
        return status;
    }
}

#include "InfoCatalog.h"
#include "../Parameters.h"
#include "../PluginProcessor.h"
#include "Routing.h"

namespace vessel::ui
{
namespace
{
std::unique_ptr<juce::PropertiesFile> openPrefsFile()
{
    juce::PropertiesFile::Options opts;
    opts.applicationName     = "VESSEL";
    opts.filenameSuffix      = ".prefs";
    opts.osxLibrarySubFolder = "Application Support";
   #if JUCE_LINUX || JUCE_BSD
    opts.folderName          = "~/.config/VESSEL";
   #else
    opts.folderName          = "VESSEL";
   #endif
    return std::make_unique<juce::PropertiesFile> (opts);
}

juce::String paramHint (int pid, bool isModDest)
{
    const auto type = vessel::spec (pid).type;
    if (type == vessel::PType::Float)
    {
        return isModDest
            ? juce::String::fromUTF8 ("Double-click type \xc2\xb7 Option/Alt-click reset \xc2\xb7 Right-click or drop mod")
            : juce::String::fromUTF8 ("Double-click type \xc2\xb7 Option/Alt-click reset \xc2\xb7 Right-click MIDI Learn");
    }
    return {};
}

const char* lfoParamBody (int offset, bool extBlock)
{
    if (! extBlock)
    {
        switch (offset)
        {
            case 0: return "Selects the LFO waveform, including random step, smooth wander, pump, or freehand Drawn.";
            case 1: return "Sets the free-running LFO frequency in Hz when tempo Sync is off.";
            case 2: return "Locks the LFO cycle to the host DAW tempo using the selected note division.";
            case 3: return "Chooses the rhythmic beat division for this LFO when Sync is active.";
            case 4: return "Bends the waveform timing symmetrically, leaning curves earlier or later in each cycle.";
            default: return nullptr;
        }
    }
    switch (offset)
    {
        case 0: return "Free runs continuously; Retrig restarts on each note; One-shot plays one cycle like an envelope.";
        case 1: return "Shifts the starting phase offset of the LFO waveform across its cycle.";
        case 2: return "Gradually ramps LFO modulation depth in after note-on for evolving vibrato or swells.";
        case 3: return "Applies slew-rate smoothing to round off sharp steps, clicks, or drawn corners.";
        case 4: return "Shifts LFO output from bipolar (-1 to +1) to unipolar (0 to +1), pushing upward from knob values.";
        default: return nullptr;
    }
}
} // namespace

bool loadHoverInfoPref()
{
    if (auto prefs = openPrefsFile())
        return prefs->getBoolValue ("hoverInfoEnabled", true);
    return true;
}

void saveHoverInfoPref (bool enabled)
{
    if (auto prefs = openPrefsFile())
    {
        prefs->setValue ("hoverInfoEnabled", enabled);
        prefs->saveIfNeeded();
    }
}

HoverInfo describeParam (const VesselProcessor* proc, int pid)
{
    using namespace vessel;
    if (pid < 0 || pid >= NUM_PARAMS) return {};

    const auto& s = spec (pid);
    juce::String title (s.name);
    juce::String body;
    const juce::String hint = paramHint (pid, routing::isDestination (pid));

    // Dynamic macro knob & route descriptions
    if (pid >= macro1 && pid <= macro8)
    {
        const int m = pid - macro1;
        const juce::String custom = proc != nullptr ? proc->macroName (m) : juce::String();
        title = custom.isNotEmpty() ? (custom + " (Macro " + juce::String (m + 1) + ")") : ("Macro " + juce::String (m + 1));
        body = "Sweeps up to six assigned destinations together. Turn to morph multiple parameters at once.";
        return { title, body, juce::String::fromUTF8 ("Drag its diamond onto any knob to route \xc2\xb7 Double-click name to rename") };
    }
    if (pid >= mac1_dest1 && pid <= mac8_amt6)
    {
        const int rel = pid - mac1_dest1;
        const int m = rel / (kMacroSlots * 2);
        const int slot = (rel % (kMacroSlots * 2)) / 2;
        const bool isAmt = (rel & 1) != 0;
        const juce::String custom = proc != nullptr ? proc->macroName (m) : juce::String();
        const juce::String mLabel = custom.isNotEmpty() ? custom : ("Macro " + juce::String (m + 1));
        const juce::String letter = juce::String::charToString ((juce::juce_wchar) ('A' + slot));
        if (isAmt)
            return { mLabel + " Route " + letter + " Depth",
                     "Sets how far this macro pushes the assigned destination (positive or inverted).",
                     juce::String::fromUTF8 ("Double-click type \xc2\xb7 Option/Alt-click zero") };
        return { mLabel + " Route " + letter + " Target",
                 "Chooses which parameter this macro slot controls.", {} };
    }

    // LFO parameters (shared logic across LFO 1..3)
    for (int l = 0; l < kNumLfos; ++l)
    {
        const int b0 = lfoBase (l), e0 = lfoExt (l);
        if (pid >= b0 && pid < b0 + 5)
            return { title, lfoParamBody (pid - b0, false), hint };
        if (pid >= e0 && pid < e0 + 5)
            return { title, lfoParamBody (pid - e0, true), hint };
        for (int slot = 0; slot < kLfoSlots; ++slot)
        {
            if (pid == lfoDestPid (l, slot))
                return { title, "Chooses which parameter LFO " + juce::String (l + 1) + " modulates on this route.", {} };
            if (pid == lfoAmtPid (l, slot))
                return { title, "Sets modulation depth and polarity sent from LFO " + juce::String (l + 1) + " to this target.",
                         juce::String::fromUTF8 ("Double-click type \xc2\xb7 Option/Alt-click zero") };
        }
    }

    // Expression & XY route slots
    if (pid >= vel_dest1 && pid <= at_amt2)
    {
        const int idx = pid - vel_dest1;
        const bool isAmt = (idx & 1) != 0;
        const char* src = idx < 4 ? "Note velocity" : idx < 8 ? "Mod wheel (CC 1)" : "Channel or polyphonic aftertouch";
        return { title,
                 isAmt ? (juce::String (src) + " modulation depth and polarity on this route.")
                       : (juce::String ("Target parameter driven by ") + juce::String (src).toLowerCase() + "."),
                 isAmt ? juce::String::fromUTF8 ("Double-click type \xc2\xb7 Option/Alt-click zero") : juce::String() };
    }

    switch (pid)
    {
        // I · SOURCE — Sub
        case sub_on:        body = "Enables the phase-locked dual sub-oscillator generator. Runs on a clean sub bus that bypasses Grain."; break;
        case sub1_oct:      body = "Sets Sub 1 octave relative to the played MIDI note (0, -1, or -2 octaves)."; break;
        case sub2_oct:      body = "Sets Sub 2 octave relative to the played MIDI note (-1, -2, or -3 octaves), phase-locked to Sub 1."; break;
        case sub1_level:    body = "Controls the output level of the primary sub oscillator."; break;
        case sub2_level:    body = "Controls the output level of the secondary deeper sub oscillator."; break;
        case sub1_shape:    body = "Morphs Sub 1 smoothly from pure sine through triangle to warm saturated harmonics."; break;
        case sub2_shape:    body = "Morphs Sub 2 smoothly from pure sine through triangle to warm saturated harmonics."; break;
        case sub_tone:      body = "Adds phase-locked harmonics above the sub so deep notes carry on smaller speakers. Rolls off above 600 Hz."; break;
        case sub_weight:    body = "Adds soft low-end saturation density to thicken the combined sub oscillators."; break;
        case sub_send:      body = "Blends how much Sub feeds into Ruin distortion versus staying cleanly parallel until after BitCrusher."; break;

        // I · SOURCE — Wavetable
        case wt_on:         body = "Enables the band-limited wavetable oscillator. Also serves as the carrier wave modulated by FM."; break;
        case wt_table:      body = "Selects the built-in Vessel table or one of the 379 bundled wavetables by category."; break;
        case wt_oct:        body = "Transposes the wavetable oscillator in whole octaves (-2 to +2)."; break;
        case wt_level:      body = "Controls the level of the wavetable oscillator entering the per-voice ladder filters."; break;
        case wt_morph:      body = "Scans smoothly across the frames of the active wavetable."; break;
        case wt_pw:         body = "Bends phase symmetry (pulse-width warping) of the wavetable waveform."; break;
        case wt_pwm:        body = "Sets how deeply the internal oscillator LFO animates pulse-width warping."; break;
        case wt_pwm_rate:   body = "Sets the speed of the internal pulse-width modulation LFO in Hz."; break;
        case wt_semi:       body = "Tunes the wavetable oscillator in semitone steps (-12 to +12)."; break;
        case wt_fine:       body = "Fine-tunes the wavetable oscillator in cents (-100 to +100)."; break;
        case wt_drift:      body = "Adds slow analog pitch drift and per-voice stereo panning spread."; break;

        // I · SOURCE — Drone
        case drone_on:      body = "Enables the 6-partial cinematic drone generator following the lowest held note."; break;
        case drone_oct:     body = "Sets the base octave offset (-2, -1, or 0) for the six drifting drone partials."; break;
        case drone_hold:    body = "Latches the drone on the last played root note so it sustains continuously after keys are released."; break;
        case drone_level:   body = "Controls the mix level of the cinematic drone layer."; break;
        case drone_tone:    body = "Opens the drone partial harmonics and dual resonant body filters from dark to bright."; break;
        case drone_motion:  body = "Increases slow amplitude/pitch drift speed and adds airy breath noise."; break;
        case drone_spread:  body = "Widens stereo panning and micro-detuning across the six drone partials."; break;
        case drone_attack:  body = "Sets the slow fade-in swell time when notes engage the drone."; break;
        case drone_release: body = "Sets how long the drone lingers and fades after releasing notes."; break;

        // I · SOURCE — Dust
        case noise_on:      body = "Enables analog tape hiss, vinyl crackle pops, and transformer mains hum."; break;
        case noise_hum_freq:body = "Selects 50 Hz (EU/UK) or 60 Hz (US) electrical mains frequency for the hum generator."; break;
        case noise_hiss:    body = "Adds warm pink-filtered analog tape hiss to the texture layer."; break;
        case noise_crackle: body = "Adds organic vinyl dust ticks and softly saturated resonant crackle pops."; break;
        case noise_hum:     body = "Adds asymmetric transformer mains hum with warm low harmonics."; break;
        case noise_tone:    body = "Adjusts the warm tape/acetate low-pass ceiling (1.1 to 9.4 kHz) shaping hiss and crackle."; break;
        case noise_dyn:     body = "Makes dust breathe dynamically with note volume instead of running constantly at full level."; break;

        // I · SOURCE — Grain
        case gran_on:       body = "Enables the live granular micro-looper. Captures and slices audio from Wavetable, Drone, and Dust (needs an active upstream source or Freeze)."; break;
        case gran_freeze:   body = "Freezes the current audio buffer into a repeating granular cloud that plays even if other sources stop."; break;
        case gran_div:      body = "Sets the host-synced rhythmic capture length used by Freeze and probabilistic Stutter loops."; break;
        case gran_size:     body = "Controls the duration of each Hann-windowed grain in milliseconds."; break;
        case gran_density:  body = "Sets how many grains spawn per second, from sparse clicks to dense clouds."; break;
        case gran_pitch:    body = "Shifts grain playback pitch independently in semitones (-24 to +24)."; break;
        case gran_stretch:  body = "Controls scan speed through a frozen or stuttering loop (0x holds position, 2x scans double speed)."; break;
        case gran_spray:    body = "Randomizes grain read position, spawn timing, and stereo panning."; break;
        case gran_reverse:  body = "Sets the probability that newly spawned grains play backward."; break;
        case gran_chance:   body = "Sets the probability per beat division of automatically triggering a rhythmic micro-stutter loop."; break;
        case gran_mix:      body = "Blends between the dry pre-bus signal and the wet granular cloud."; break;

        // I · SOURCE — FM
        case fm_on:         body = "Enables the through-zero sine FM modulator bending the Wavetable carrier's phase. Requires Wavetable to be active."; break;
        case fm_ratio:      body = "Sets the modulator-to-carrier frequency ratio (harmonic integers or metallic fractional ratios)."; break;
        case fm_index:      body = "Controls continuous phase-modulation depth applied to the Wavetable carrier."; break;
        case fm_feedback:   body = "Feeds the FM modulator back into itself for sharper, saw-like or noisy metallic overtones."; break;
        case fm_env:        body = "Adds a decaying transient FM burst on every note-on for plucked bells and aggressive attacks."; break;
        case fm_decay:      body = "Sets the decay time of the per-note FM index envelope."; break;
        case fm_fine:       body = "Detunes the FM modulator ratio in cents for beating, chorusing, or inharmonic tension."; break;
        case fm_key:        body = "Attenuates FM depth on higher notes to keep upper registers clean and musical."; break;

        // VOICE
        case voice_mode:    body = "Poly plays up to 16 voices; Mono retriggers a single voice; Legato glides smoothly across overlapping notes."; break;
        case glide:         body = "Time in milliseconds for a legato slide to cover 99% of the interval."; break;
        case amp_a:         body = "Controls how quickly note volume rises after key press (analog RC attack curve)."; break;
        case amp_d:         body = "Controls how quickly note volume falls from peak down to the Sustain level."; break;
        case amp_s:         body = "Sets the held amplitude level while a key remains pressed."; break;
        case amp_r:         body = "Controls how long a voice fades out after releasing the key."; break;

        // II · RUIN
        case pre_tilt:      body = "Tilts lows vs. highs before Tube saturation to push either bass weight or crisp grit into distortion."; break;
        case pre_pivot:     body = "Sets the fulcrum frequency in Hz around which Pre Tilt boosts one side and cuts the other."; break;
        case post_tilt:     body = "Re-balances lows vs. highs immediately after Tube saturation inside the oversampled Ruin core."; break;
        case post_pivot:    body = "Sets the fulcrum frequency in Hz for Post Tilt tone shaping."; break;
        case tube_on:       body = "Enables anti-aliased vacuum-tube saturation at 8x below 88.2 kHz and 4x at higher rates."; break;
        case tube_mode:     body = "Switches tube topology: Triode (warm even harmonics), Pentode (edgy crunch), or Starved (sagging fuzz)."; break;
        case tube_drive:    body = "Pushes input gain into the tube shaper for smooth warmth up to heavy saturation."; break;
        case tube_bias:     body = "Offsets the DC operating point of the tube stage to add asymmetric even-order harmonics."; break;
        case tube_mix:      body = "Blends parallel dry signal with the saturated tube output."; break;
        case tube_out:      body = "Compensates output level leaving the Tube stage (-24 to +12 dB)."; break;
        case bias_on:       body = "Enables stateful magnetic hysteresis tape saturation and dynamic power-supply bias sag."; break;
        case bias_amount:   body = "Sets static magnetic bias offset, introducing warm transformer asymmetry."; break;
        case bias_sag:      body = "Simulates voltage sag under loud transients for spongy, breathing analog compression."; break;
        case bias_sat:      body = "Drives the stateful magnetic hysteresis core for iron-transformer thickness and glue."; break;
        case bias_speed:    body = "Controls how fast the sagging power supply recovers after loud hits."; break;
        case crush_on:      body = "Enables bit-depth quantization and sample-rate reduction with pre/post anti-aliasing filters."; break;
        case crush_bits:    body = "Reduces signal resolution down to 1-bit lo-fi crunch and quantization noise."; break;
        case crush_rate:    body = "Lowers the sample-and-hold clock frequency for gritty aliasing and digital ring."; break;
        case crush_pre:     body = "Filters the input and interpolates between samples at uneven clock rates. Turn both filters down for raw steps."; break;
        case crush_post:    body = "Softens the edge of each held sample and filters out high-frequency images."; break;
        case crush_mix:     body = "Blends the crushed lo-fi signal with the clean signal."; break;
        case vhs_on:        body = "Enables vintage VHS tape pitch instability, flutter, dropout wear, and oxide roll-off."; break;
        case vhs_wow:       body = "Adds slow cyclic pitch warble like a stretched capstan belt."; break;
        case vhs_flutter:   body = "Adds faster high-frequency tape transport shimmer and pitch wobble."; break;
        case vhs_drift:     body = "Adds organic random speed wandering across left and right channels."; break;
        case vhs_rate:      body = "Sets the main cyclic speed of the VHS wow modulation in Hz."; break;
        case vhs_age:       body = "Saturates the body and softens bright peaks separately at 4×. Higher settings add oxide loss and dropouts."; break;
        case tape_mode:     body = "Triggers realistic tape-deck spin-up on note-on, spin-down on release, or both."; break;
        case tape_start:    body = "Sets how long the capstan motor takes to accelerate up to normal pitch."; break;
        case tape_stop:     body = "Sets how long the tape deck takes to brake down to a full pitch stop."; break;

        // III · SHAPE
        case flt_on:        body = "Enables the dual 64-bit nonlinear ZDF transistor ladder filters per voice."; break;
        case flt_route:     body = "Routes Ladder A and B in Serial (steeper), Parallel (dual peaks), or A Only."; break;
        case flt_a_cut:     body = "Sets Ladder A low-pass cutoff frequency in Hz."; break;
        case flt_a_res:     body = "Boosts resonant peak around Ladder A cutoff up to warm self-oscillation."; break;
        case flt_b_cut:     body = "Sets Ladder B low-pass cutoff frequency in Hz (active in Serial and Parallel routing)."; break;
        case flt_b_res:     body = "Boosts resonant peak around Ladder B cutoff up to warm self-oscillation."; break;
        case flt_drive:     body = "Drives the nonlinear transistor input stage of the ladder filters for thick analog grit."; break;
        case flt_env:       body = "Controls how far the Filter ADSR envelope sweeps Ladder A and B cutoffs (positive or inverted)."; break;
        case flt_key:       body = "Tracks filter cutoff with MIDI note pitch so higher notes stay brighter."; break;
        case fenv_a:        body = "Sets how quickly the filter envelope opens after note-on."; break;
        case fenv_d:        body = "Sets how quickly the filter envelope falls from peak to Filter Sustain."; break;
        case fenv_s:        body = "Sets the held filter envelope level while keys stay pressed."; break;
        case fenv_r:        body = "Sets how long the filter envelope closes after key release."; break;
        case envf_on:       body = "Enables the dynamic envelope-follower low-pass filter reacting to signal loudness."; break;
        case envf_cut:      body = "Sets the resting base cutoff frequency of the envelope-follower filter."; break;
        case envf_depth:    body = "Sets how strongly input loudness opens (positive) or ducks (negative) the follower filter."; break;
        case envf_res:      body = "Adds resonant emphasis to the envelope-follower filter sweep."; break;
        case envf_attack:   body = "Sets how fast the envelope detector reacts to incoming transients."; break;
        case envf_release:  body = "Sets how smoothly the envelope detector falls back toward base cutoff."; break;
        case envf_mix:      body = "Blends the dynamic follower filter with the dry signal."; break;
        case unmask_on:     body = "Enables dynamic low-end carving keyed by Sub so drone and body never muddy the bass."; break;
        case unmask_freq:   body = "Sets the upper cutoff of the sub frequency band dynamically carved out of non-sub layers."; break;
        case unmask_depth:  body = "Sets maximum dB of low-end reduction applied whenever the Sub oscillator speaks."; break;
        case unmask_release:body = "Sets how fast the carved lows recover once the Sub oscillator drops away."; break;
        case form_on:       body = "Enables the vocal formant and resonant cello-body filter bank."; break;
        case form_vowel:    body = "Morphs continuously across vocal formant shapes A, E, I, O, and U."; break;
        case form_body:     body = "Blends wooden acoustic cello-body resonances into the formant bank."; break;
        case form_shift:    body = "Shifts all formant frequencies up or down in semitones without changing note pitch."; break;
        case form_res:      body = "Sharpens the formant bandpass peaks for more pronounced talking vocal character."; break;
        case form_mix:      body = "Blends the vocal formant filter with the dry signal."; break;
        case res_on:        body = "Enables the 8-mode physical-modeling acoustic resonator (strings, tubes, bells, plates, gongs)."; break;
        case res_model:     body = "Selects the vibrating physical body: waveguide String/Tube or modal Bell, Bar, Membrane, Plate, Bowl, Gong."; break;
        case res_tune:      body = "Transposes the resonator pitch in semitones relative to played MIDI notes."; break;
        case res_decay:     body = "Controls how long the physical resonator rings out after being struck or excited."; break;
        case res_bright:    body = "Controls high-frequency damping across upper overtones (darker wood vs. shimmering metal)."; break;
        case res_stiff:     body = "Adds dispersion/inharmonicity so upper partials stretch sharp like stiff piano strings or metal."; break;
        case res_pos:       body = "Moves the strike or pluck position along the string/plate, emphasizing different harmonic nodes."; break;
        case res_damper:    body = "Controls how quickly releasing a key damps the resonator tail (0% lets notes ring freely)."; break;
        case res_input:     body = "Controls how much continuous synth audio excites the resonator body."; break;
        case res_strike:    body = "Controls the strength of the per-note mallet/pluck impulse exciting the resonator."; break;
        case res_mix:       body = "Blends the physical resonator output with the dry signal."; break;

        // IV · SPACE
        case z_on:          body = "Enables front-to-back Z-axis micro-delay and psychoacoustic distance placement."; break;
        case z_depth:       body = "Turn left for distance and reflections or right for presence. The centre leaves the signal unchanged."; break;
        case conv_on:       body = "Enables the impulse-response convolution body for gritty rooms, pipes, speakers, or custom IRs."; break;
        case conv_ir:       body = "Chooses a built-in acoustic cabinet/room impulse response or your loaded User IR file."; break;
        case conv_size:     body = "Resamples the impulse response shorter or longer to shrink or stretch the physical space."; break;
        case conv_mix:      body = "Blends the convolved acoustic space with the dry signal."; break;
        case verb_on:       body = "Enables the deep Black Hole algorithmic reverb with modulated tails and infinite freeze."; break;
        case verb_size:     body = "Scales the virtual chamber size from tight dark caverns to vast cosmic halls."; break;
        case verb_decay:    body = "Sets reverb decay time up to 60 seconds for cinematic pads and tails."; break;
        case verb_inf:      body = "Locks reverb feedback into an endless sustained wash (infinite hold)."; break;
        case verb_damp:     body = "Rolls off bright highs inside the reverb loop so tails darken naturally over time."; break;
        case verb_mod:      body = "Adds lush internal pitch modulation across the reverb tank to prevent metallic ringing."; break;
        case verb_pre:      body = "Delays the onset of the reverb wash so initial note attacks stay punchy and upfront."; break;
        case verb_low:      body = "High-pass filters the reverb input to keep deep sub bass out of the reverb wash."; break;
        case verb_mix:      body = "Blends the Black Hole reverb tail with the dry signal."; break;
        case haas_on:       body = "Enables mono-safe Haas stereo widening applied strictly to the side channel."; break;
        case haas_time:     body = "Sets the side-channel Haas micro-delay time in milliseconds for wider stereo perception."; break;
        case haas_width:    body = "Controls the amount of widened side signal blended into the stereo field."; break;
        case haas_xover:    body = "Keeps frequencies below this crossover untouched so low bass stays phase-locked and mono."; break;

        // V · PRESSURE & MASTER RAIL
        case ott_on:        body = "Enables 3-band upward + downward OTT-style multiband compression."; break;
        case ott_depth:     body = "Controls overall dry/wet compression intensity across all three bands."; break;
        case ott_time:      body = "Scales attack and release timing faster or slower across all three multiband detectors."; break;
        case ott_up:        body = "Boosts quiet details upward toward the threshold for hyper-dense modern texture."; break;
        case ott_down:      body = "Clamps loud peaks downward for tight, controlled cinematic impact."; break;
        case ott_lox:       body = "Sets the crossover frequency separating the Low and Mid compression bands."; break;
        case ott_hix:       body = "Sets the crossover frequency separating the Mid and High compression bands."; break;
        case ott_low:       body = "Adjusts post-compression makeup gain for the Low band (-12 to +12 dB)."; break;
        case ott_mid:       body = "Adjusts post-compression makeup gain for the Mid band (-12 to +12 dB)."; break;
        case ott_high:      body = "Adjusts post-compression makeup gain for the High band (-12 to +12 dB)."; break;
        case ott_in:        body = "Adjusts input drive into the multiband compressor (-12 to +12 dB)."; break;
        case ott_out:       body = "Adjusts overall output makeup gain leaving the multiband stage (-12 to +12 dB)."; break;
        case duck_on:       body = "Enables sub-keyed ducking on the Drone and Dust layers so the Sub hits cleanly."; break;
        case duck_mode:     body = "Follow tracks the sub envelope dynamically; Pump triggers a rhythmic dip on every note-on."; break;
        case duck_depth:    body = "Sets how deeply Drone and Dust duck out of the way of the Sub."; break;
        case duck_release:  body = "Controls how smoothly Drone and Dust swell back in after ducking."; break;
        case mono_on:       body = "Enables M/S bass mono collapse below Mono Hz (Out Cut/Res filter stays active independently)."; break;
        case mono_freq:     body = "Collapses stereo side information to mono below this frequency for club-safe low end."; break;
        case exc_on:        body = "Turns on the exciter, which adds high harmonics (4x oversampled)."; break;
        case exc_freq:      body = "Sets the high-pass cutoff above which the harmonic exciter generates extra upper harmonics."; break;
        case exc_amount:    body = "How much of the exciter's added harmonics goes into the output."; break;
        case exc_harm:      body = "Drives the exciter shaper harder for brighter, more aggressive upper-harmonic bite."; break;
        case v2_peak_guard: body = "With Clipper on, ease loud attacks and overlapping notes down together before they hit the clipper. Switch off to drive the clipper directly."; break;
        case clip_on:       body = "Enables the 4x oversampled ADAA2 master clipper and true-peak ceiling limiter."; break;
        case clip_ceiling:  body = "Sets the maximum output peak ceiling in dBFS enforced by the master clipper and limiter."; break;
        case out_gain:      body = "Master output trim feeding the final clipper stage (-24 to +12 dB)."; break;
        case in_level:      body = "Blends external DAW audio input into VESSEL's engine to use VESSEL as an effects rack."; break;
        case vel_amp:       body = "Controls how strongly MIDI key velocity scales voice amplitude (0% = full volume at every touch)."; break;

        // V2 Master Output Resonant Filter & V2 DSP params
        case v2_out_cut:    body = "Master 12 dB/oct resonant low-pass filter right before the output clipper. Roll down to smooth harsh highs or sweep the full synth + FX chain."; break;
        case v2_out_res:    body = "Adds warm soft-saturated analog resonance at the Out Cutoff frequency for musical master filter sweeps."; break;
        case v2_organic_amt:body = "Adds subtle per-voice 1/f analog pitch and filter component drift (bass-locked below 120 Hz)."; break;
        case v2_organic_floor: body = "Blends a quiet analog thermal noise floor into the output bus."; break;
        case v2_organic_mono:  body = "Anchors frequencies below 120 Hz to phase-coherent mono in the organic bus."; break;
        case v2_vel_curve:  body = "Shapes incoming key velocity before the amp and modulation routes. Fixed evens out all strikes."; break;
        case v2_pb_range:   body = "Sets the global pitch wheel range in semitones."; break;
        case v2_mpe_on:     body = "Enable independent bend, pressure and slide on MPE member channels. Regular polyphonic aftertouch works with this off."; break;
        case v2_mpe_bend:   body = "Match the pitch bend range of individual notes to your MPE controller."; break;
        case v2_slide_dest1: case v2_slide_dest2: case v2_slide_amt1: case v2_slide_amt2:
            body = "Route slide (CC 74) to a parameter. Voice destinations can follow individual MPE notes."; break;
        case v2_breath_dest1: case v2_breath_dest2: case v2_breath_amt1: case v2_breath_amt2:
            body = "Use breath (CC 2) to shape a phrase. Negative depth reverses the movement."; break;
        case v2_xy_x_dest1: case v2_xy_x_dest2: case v2_xy_x_amt1: case v2_xy_x_amt2:
            body = "Set what changes when the pad moves left or right. Centre applies no offset."; break;
        case v2_xy_y_dest1: case v2_xy_y_dest2: case v2_xy_y_amt1: case v2_xy_y_amt2:
            body = "Set what changes when the pad moves down or up. Centre applies no offset."; break;
        case v2_tex_mode:   body = "Selects the procedural texture generator character (Tape Air, Sub Weight, or Metal Exciter)."; break;
        case v2_tex_mix:    body = "Blends the procedural texture layer into the pre-bus."; break;
        case v2_tex_tone:   body = "Shapes brightness of the procedural texture layer."; break;
        case v2_tex_drive:  body = "Adjusts saturation density of the procedural texture layer."; break;
        case v2_lpg_mode:   body = "Engages the CdS vactrol low-pass gate on per-voice filter, VCA, or both for woody plucks."; break;
        case v2_lpg_decay:  body = "Sets the sluggish two-stage photoresistor ring decay time of the vactrol LPG."; break;
        case v2_lpg_strike: body = "Blends percussive LED strike plucks versus sustained gate opening on the vactrol LPG."; break;
        case v2_fb_filter:  body = "Feeds post-ladder audio back into the filter input at 4x oversampling for aggressive grit."; break;
        case v2_fb_fm:      body = "Routes post-filter audio back into wavetable phase modulation for chaotic analog feedback."; break;
        case v2_rail_sag:   body = "Simulates shared polyphonic power-rail voltage sag across voices during dense chords."; break;
        case v2_rail_time:  body = "Sets the RC recovery time of the polyphonic power-rail sag model."; break;
        case v2_disp_stages:body = "Engages a 4-to-8 stage all-pass phase disperser for liquid, zappy modern bass transients."; break;
        case v2_disp_freq:  body = "Sets the center frequency of the all-pass phase dispersion sweep."; break;
        case v2_disp_pinch: body = "Tightens the Q resonance of the all-pass dispersion cluster."; break;
        case v2_bbd_mode:   body = "Turns on the bucket-brigade chorus: Mode I, Mode II or Ensemble."; break;
        case v2_bbd_rate:   body = "Sets the modulation LFO speed of the BBD analog chorus."; break;
        case v2_bbd_depth:  body = "Sets clock-modulation pitch depth of the BBD analog chorus."; break;
        case v2_bbd_tone:   body = "Controls the dark analog anti-imaging low-pass filter on the BBD chorus output."; break;
        case v2_bbd_mix:    body = "Blends the wet BBD analog chorus with the dry signal."; break;
        default:            body = "Adjusts " + title + "."; break;
    }

    return { title, body, hint };
}

HoverInfo describeModule (const juce::String& t)
{
    auto mTitle = [] (const char* name, const char* num)
    {
        return juce::String (name) + juce::String::fromUTF8 (" \xc2\xb7 ") + juce::String (num);
    };
    const auto k = t.toLowerCase();
    if (k == "sub")         return { mTitle ("Sub", "01"), "Dual phase-locked sub oscillators on a dedicated clean bass bus. Bypasses Grain and enters Ruin only via To Ruin.", {} };
    if (k == "wavetable")   return { mTitle ("Wavetable", "05"), "Band-limited wavetable oscillator with 379 bundled tables, pulse-width warping, and drift. Also acts as the carrier for FM.", {} };
    if (k == "drone")       return { mTitle ("Drone", "03"), "Six slowly drifting harmonic partials tracking the lowest held note, with dual body filters and breath texture.", {} };
    if (k == "dust")        return { mTitle ("Dust", "04"), "Analog vinyl and tape texture generator producing warm hiss, soft crackle pops, and mains hum.", {} };
    if (k == "grain")       return { mTitle ("Grain", "02"), "Live granular micro-looper capturing audio from Wavetable, Drone, and Dust for pitch clouds, stutters, or frozen loops.", {} };
    if (k == "fm")          return { mTitle ("FM", "27"), "Through-zero sine phase modulator that bends the Wavetable oscillator's phase. Requires Wavetable to be enabled.", {} };
    if (k == "voice")       return { "Voice & Amp", "Sets poly/mono/legato allocation, glide time, and the main analog RC amplitude envelope.", {} };
    if (k == "tilt")        return { mTitle ("Tilt", "15"), "Pre- and post-saturation tilt EQs that shift spectral weight entering and leaving the Tube stage.", {} };
    if (k == "tube")        return { mTitle ("Tube", "06"), "Up to 8x oversampled anti-aliased tube saturation with Triode, Pentode, and Starved topologies.", {} };
    if (k == "bias")        return { mTitle ("Bias", "10"), "Stateful magnetic hysteresis tape saturation and dynamic voltage-sag compression.", {} };
    if (k == "crush")       return { mTitle ("Crush", "09"), "Bit-depth and sample-rate reduction with pre/post tone filtering for vintage digital grit.", {} };
    if (k == "vhs")         return { mTitle ("VHS", "07"), "Analog tape transport wow, flutter, stereo drift, and worn-oxide age roll-off.", {} };
    if (k == "motor")       return { mTitle ("Motor", "08"), "Playable tape-deck start/stop capstan motor that pitches audio down to a halt or spins up on note-on.", {} };
    if (k == "ladders")     return { mTitle ("Ladders", "11"), "Dual per-voice 64-bit nonlinear ZDF transistor ladder filters with drive, key tracking, and dedicated ADSR.", {} };
    if (k == "follower")    return { mTitle ("Follower", "12"), "Dynamic low-pass filter whose cutoff moves automatically with incoming signal loudness.", {} };
    if (k == "unmask")      return { mTitle ("Unmask", "13"), "Sub-keyed dynamic low-end carver that scoops mud out of drone and body whenever Sub plays.", {} };
    if (k == "vox")         return { mTitle ("Vox", "14"), "Morphing vocal vowel formant bank paired with resonant wooden cello-body filtering.", {} };
    if (k == "resonator")   return { mTitle ("Resonator", "26"), "Physical-modeling acoustic resonator with waveguide (String, Tube) and modal (Bell, Bar, Plate, Bowl, Gong) bodies.", {} };
    if (k == "z-depth")     return { mTitle ("Z-Depth", "18"), "A short delay that moves the sound toward you or further back.", {} };
    if (k == "xy pad")      return { t, "Perform two gestures at once. Each axis controls two destinations.", {} };
    if (k == "midi")        return { t, "Set the keyboard response, MPE range and continuous controller assignments.", {} };
    if (k == "texture")     return { t, "Blend in a texture, change the drift of the voices or make the power rail respond to chords.", {} };
    if (k == "shape")       return { t, "Shape the attack with a low-pass gate, ladder feedback and phase dispersion.", {} };
    if (k == "chorus")      return { t, "Choose a bucket-brigade chorus voice and bring it in with Mix.", {} };
    if (k == "body")        return { mTitle ("Body", "17"), "Convolution engine with built-in gritty acoustic spaces plus custom WAV/AIFF/FLAC impulse-response loading.", {} };
    if (k == "black hole")  return { mTitle ("Black Hole", "16"), "Large modulated reverb with decays up to 60 seconds and an infinite hold.", {} };
    if (k == "haas")        return { mTitle ("Haas", "19"), "Mono-safe side-channel micro-delay widener that expands stereo width above a chosen bass crossover.", {} };
    if (k == "multiband")   return { mTitle ("Multiband", "21"), "Three-band compressor that pushes loud parts down and brings quiet detail up.", {} };
    if (k == "ducker")      return { mTitle ("Ducker", "23"), "Sub-keyed ducker on Drone and Dust layers so low-end hits cut cleanly through dense textures.", {} };
    if (k == "clipper")     return { mTitle ("Clipper", "25"), "4x oversampled ADAA2 master clipper, output trim, external audio input blend, and true-peak ceiling.", {} };
    if (k == "exciter")     return { mTitle ("Exciter", "24"), "Adds high harmonics for a brighter, sharper top end (4x oversampled).", {} };
    if (k == "mono & tone") return { mTitle ("Mono & Tone", "22"), "Master bass mono collapse plus a 64-bit resonant low-pass tone filter right before the output clipper.", {} };
    return { t, {}, {} };
}

HoverInfo describeStage (int stageIndex)
{
    switch (stageIndex)
    {
        case 0: return { juce::String::fromUTF8 ("I \xc2\xb7 Source"),   "Sound generators and live input textures: dual Sub, Wavetable, Drone, Dust, Grain micro-looper, and FM modulator.", {} };
        case 1: return { juce::String::fromUTF8 ("II \xc2\xb7 Ruin"),    "Harmonic destruction and tape wear: Pre/Post Tilt EQ, Tube drive, Bias hysteresis, BitCrusher, VHS, and Tape Motor.", {} };
        case 2: return { juce::String::fromUTF8 ("III \xc2\xb7 Shape"),  "Spectral sculpting and resonance: Dual ZDF Ladders, Envelope Follower, Sub Unmasker, Vox formants, and Physical Resonator.", {} };
        case 3: return { juce::String::fromUTF8 ("IV \xc2\xb7 Space"),   "Depth and stereo dimension: Z-Depth distance, Convolution Body (built-in + user IRs), Black Hole reverb, and Haas width.", {} };
        case 4: return { juce::String::fromUTF8 ("V \xc2\xb7 Pressure"), "Final dynamics and punch: 3-band OTT Multiband compressor and sub-keyed Ducker, feeding the Master Rail.", {} };
        default: return {};
    }
}

//==============================================================================
InfoPopup::InfoPopup()
{
    setInterceptsMouseClicks (false, false);
    setVisible (false);
}

void InfoPopup::setEnabled (bool shouldEnable)
{
    enabled = shouldEnable;
    if (! enabled) hideNow();
}

void InfoPopup::hideNow()
{
    showing = false;
    alpha = 0.0f;
    pending = {};
    shown = {};
    if (isVisible()) setVisible (false);
}

void InfoPopup::updateHover (const HoverInfo& info, juce::Point<int> canvasPos, juce::Rectangle<int> canvasBounds, bool suppress)
{
    if (! enabled || suppress || info.isEmpty())
    {
        pending = {};
        if (showing || isVisible())
        {
            showing = false;
            alpha = 0.0f;
            shown = {};
            setVisible (false);
        }
        return;
    }

    const double now = juce::Time::getMillisecondCounterHiRes();

    if (info != pending)
    {
        pending = info;
        pendingPos = canvasPos;
        hoverSinceMs = now;
        if (showing && info != shown)
        {
            // Keep brief warm window when gliding from one control to another
            lastShownMs = now;
        }
    }

    const bool warmGlide = (now - lastShownMs) < 450.0;
    const double delayMs = warmGlide ? 110.0 : 340.0;

    if (! showing || shown != pending)
    {
        if (now - hoverSinceMs >= delayMs)
        {
            shown = pending;
            layoutFor (shown, pendingPos, canvasBounds);
            showing = true;
            lastShownMs = now;
            alpha = warmGlide ? 0.55f : 0.15f;
            setVisible (true);
            toFront (false);
            repaint();
        }
        return;
    }

    lastShownMs = now;
    if (alpha < 1.0f)
    {
        alpha = std::min (1.0f, alpha + 0.24f);
        repaint();
    }
}

void InfoPopup::layoutFor (const HoverInfo& info, juce::Point<int> canvasPos, juce::Rectangle<int> canvasBounds)
{
    constexpr float padX = 11.0f, padTop = 9.0f, padBot = 9.0f;
    constexpr float maxW = 282.0f, minW = 190.0f;

    const float titleW = type::width (type::caps (10.5f, 0.16f), info.title.toUpperCase()) + 16.0f;
    const float bodyNaturalW = info.body.isNotEmpty() ? type::width (type::value (12.5f), info.body) : 0.0f;
    const float hintNaturalW = info.hint.isNotEmpty() ? type::width (type::value (10.5f), info.hint) : 0.0f;
    const float idealContentW = std::max ({ titleW, std::min (bodyNaturalW + 8.0f, maxW - padX * 2.0f),
                                            std::min (hintNaturalW + 8.0f, maxW - padX * 2.0f) });
    cardWidth = std::clamp (idealContentW + padX * 2.0f, minW, maxW);
    const float innerW = cardWidth - padX * 2.0f;

    titleH = 16.0f;
    bodyLayout = {};
    bodyH = 0.0f;
    if (info.body.isNotEmpty())
    {
        juce::AttributedString as;
        as.setJustification (juce::Justification::topLeft);
        as.setLineSpacing (2.0f);
        as.append (info.body, type::value (12.5f), ink::pewter);
        bodyLayout.createLayout (as, innerW);
        bodyH = bodyLayout.getHeight();
    }

    hintH = 0.0f;
    if (info.hint.isNotEmpty())
    {
        juce::AttributedString hs;
        hs.setJustification (juce::Justification::topLeft);
        hs.append (info.hint, type::value (10.5f), ink::violet.withAlpha (0.82f));
        juce::TextLayout hl;
        hl.createLayout (hs, innerW);
        hintH = hl.getHeight() + 8.0f;
    }

    const float totalH = padTop + titleH + (bodyH > 0.0f ? 4.0f + bodyH : 0.0f) + hintH + padBot;
    const int w = juce::roundToInt (std::ceil (cardWidth));
    const int h = juce::roundToInt (std::ceil (totalH));

    // Anchor beside the cursor; flip cleanly if near the right or bottom edge
    constexpr int gapX = 14, gapY = 18, margin = 8;
    int x = canvasPos.x + gapX;
    int y = canvasPos.y + gapY;
    if (x + w > canvasBounds.getRight() - margin)
        x = canvasPos.x - w - gapX;
    if (y + h > canvasBounds.getBottom() - margin)
        y = canvasPos.y - h - 12;

    x = juce::jlimit (canvasBounds.getX() + margin, std::max (canvasBounds.getX() + margin, canvasBounds.getRight() - margin - w), x);
    y = juce::jlimit (canvasBounds.getY() + margin, std::max (canvasBounds.getY() + margin, canvasBounds.getBottom() - margin - h), y);

    setBounds (x, y, w, h);
}

void InfoPopup::paint (juce::Graphics& g)
{
    if (! showing || shown.isEmpty() || alpha <= 0.01f) return;

    using namespace ink;
    const auto b = getLocalBounds().toFloat();
    constexpr float padX = 11.0f, padTop = 9.0f;
    const float a = alpha;

    // Subtle dark backing + crisp hairline border + top violet accent
    g.setColour (voidc.withAlpha (0.95f * a));
    g.fillRoundedRectangle (b, 4.0f);
    g.setColour (basin.withAlpha (0.60f * a));
    g.fillRoundedRectangle (b.reduced (1.0f), 3.5f);
    g.setColour (violet.withAlpha (0.50f * a));
    g.drawRoundedRectangle (b.reduced (0.5f), 4.0f, 1.0f);
    g.setColour (violet.withAlpha (0.90f * a));
    g.fillRect (juce::Rectangle<float> (b.getX() + 10.0f, b.getY() + 0.5f, b.getWidth() - 20.0f, 1.5f));

    // Diamond sigil + title
    const float titleY = padTop;
    g.setColour (violet.withAlpha (a));
    g.fillPath (diamond ({ padX + 3.5f, titleY + titleH * 0.5f }, 5.5f));
    drawCaps (g, shown.title, { padX + 12.0f, titleY, b.getWidth() - padX * 2.0f - 12.0f, titleH },
              10.5f, frost.withAlpha (a), juce::Justification::centredLeft, 0.16f);

    float y = titleY + titleH;
    if (bodyH > 0.0f)
    {
        y += 4.0f;
        juce::Graphics::ScopedSaveState ss (g);
        g.setOpacity (a);
        bodyLayout.draw (g, { padX, y, b.getWidth() - padX * 2.0f, bodyH + 2.0f });
        y += bodyH;
    }

    if (shown.hint.isNotEmpty())
    {
        y += 4.0f;
        drawRule (g, y, padX, b.getWidth() - padX, seamHi.withAlpha (0.85f * a));
        y += 4.0f;
        juce::AttributedString hs;
        hs.setJustification (juce::Justification::topLeft);
        hs.append (shown.hint, type::value (10.5f), violet.withAlpha (0.82f * a));
        juce::TextLayout hl;
        hl.createLayout (hs, b.getWidth() - padX * 2.0f);
        hl.draw (g, { padX, y, b.getWidth() - padX * 2.0f, hintH });
    }
}
} // namespace vessel::ui

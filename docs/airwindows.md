# Airwindows review for VESSEL 2.1.3

The aim was to keep an audible difference between a worn tape pad, a hard digital rhythm and a clean sub. A processor has to fit the existing controls, note timing, CPU budget and saved sessions.

The comparison covered 98 processing files from [Chris Johnson's Airwindows source tree](https://github.com/airwindows/airwindows/tree/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src). The links below point to the revision reviewed. This was a source review across the signal path. The measured comparisons cover VESSEL 2.1.2 and the integrated changes in 2.1.3. They do not rank 98 plug-ins by sound.

## What to play

- **Moon Pool** and **Slow Cinema** use VHS. Hold a chord and raise Age. The body compresses and bright peaks soften separately. Keep Wow, Flutter and Drift down to hear the colour on a steady pitch. High Age settings still cause intentional dropouts.
- **Radio Viola** and **Static Charge** use Crush. Turn Pre Flt and Post Flt down for a hard, stepped sound. Raise Pre Flt for a steadier capture at uneven clock rates. Post Flt softens the first sample of each new step and filters the result.
- **Z-Axis** is neutral at the centre. Turn left to bring in distance and reflections, or right for presence. This also affects older sessions that had Z-Axis on at zero.
- **Tuned Rain** has all three switched off in the factory patch. It is a useful check on the unchanged strike and release path.

## Listening comparison

The 48-second comparison in the local macOS archive uses identical MIDI and matched loudness in each pair. The first six seconds of each pair are VESSEL 2.1.2. The next six seconds are VESSEL 2.1.3.

| Start | Sound | Settings |
|---|---|---|
| 00:00 | Moon Pool | Factory VHS |
| 00:12 | Radio Viola | Factory Crush |
| 00:24 | Static Charge | Crush at 100% mix, 10 bits, 69% Pre and 85% Post |
| 00:36 | Tuned Rain | VHS enabled for this comparison only, 78% Age and no pitch movement |

## Signal path decisions

| VESSEL stage | Airwindows sources | Decision |
|---|---|---|
| Wavetable, through-zero FM, pitch and sub pair | [RingModulator][RingModulator] [Pafnuty2][Pafnuty2] [BassKit][BassKit] [FathomFive][FathomFive] [DubSub2][DubSub2] | Preserve note-locked oscillators and direct harmonic synthesis. Deriving harmonics or sub cycles from a mixed input loses the independent phase and pitch of each key. |
| Drone, tape air, metal and low textures | [VoiceOfTheStarship][VoiceOfTheStarship] [DarkNoise][DarkNoise] [Texturize][Texturize] [TexturizeMS][TexturizeMS] [OrbitKick][OrbitKick] | Keep partials that track the lowest held note, deterministic seeds, strike timing and a voice gate that closes to silence. |
| Dust, hiss, crackle, hum and drift | [Noise][Noise] [TapeDust][TapeDust] [DeHiss][DeHiss] [DeCrackle][DeCrackle] [Flutter2][Flutter2] | Keep the separate sources. A global declicker could suppress deliberate attacks. The existing modal fade treats a new strike at its source. |
| Granular looper, freeze, stutter and pitch | [GlitchShifter][GlitchShifter] [PitchDelay][PitchDelay] [Echojam][Echojam] | Keep the captured grain boundaries, individual splice fades and pitch-dependent sinc bandwidth. The reference effects recirculate or splice a different type of signal. |
| Modulation, performance and note ownership | [SoftClock3][SoftClock3] [Tremolo][Tremolo] [TremoSquare][TremoSquare] [AutoPan][AutoPan] | Keep the retriggerable, tempo-aware, drawable LFO and per-key pressure, glide and MIDI ownership. Audio effects have no matching note lifecycle. |
| Voice filters, low-pass gate, supply and feedback | [ZAcidLowpass][ZAcidLowpass] [BiquadNonLin][BiquadNonLin] [Gatelope][Gatelope] [PowerSag2][PowerSag2] [SoftGate][SoftGate] | Keep self-oscillation tracking, 4× ladder feedback, shared rail loading and the two-stage vactrol response to a note strike. |
| Pre and post tilt | [ToneSlant][ToneSlant] [Baxandall3][Baxandall3] | Preserve the adjustable pivot and complementary drive compensation inside the oversampled path. |
| Tube, drive and starvation | [Tube2][Tube2] [SingleEndedTriode][SingleEndedTriode] [HardVacuum][HardVacuum] [Spiral2][Spiral2] [PurestSaturation][PurestSaturation] [Density3][Density3] [BassDrive][BassDrive] | Keep the three tube modes with second-order antiderivative antialiasing, matched dry delay, continuous bias and sag. A single transfer curve changes saved drive settings. |
| Magnetic bias and transformer | [Coils2][Coils2] [TapeBias][TapeBias] [IronOxideClassic2][IronOxideClassic2] | Keep the flux envelope, remanence and low-frequency modulation of the upper harmonics. The oversampler is shared with the tube. |
| VHS recording | [ToTape6][ToTape6] [ToTape8][ToTape8] [ToTape9][ToTape9] [Dubly3][Dubly3] [Sinew][Sinew] [Acceleration2][Acceleration2] | Adapt ToTape8's mid roller and sign-dependent cosine loss. Keep VESSEL's low-band saturation. Smooth the polarity and overload transitions, then process the residual at 4×. Leave output limiting to Pressure and avoid adding head resonance to the sub. |
| VHS motion and tape stop | [Flutter2][Flutter2] [TapeDelay2][TapeDelay2] [SampleDelay][SampleDelay] | Keep the stereo-linked sinc read, variable motor acceleration, note triggers and parked silence. The recorder uses 54 samples of the existing tape delay. |
| Crush | [DeRez][DeRez] [DeRez2][DeRez2] [DeRez3][DeRez3] [DeRez4][DeRez4] [DeRez5][DeRez5] [HipCrush][HipCrush] [BitGlitter][BitGlitter] [Dark][Dark] | Adapt DeRez's fractional capture and first-sample blend. Measure overrun in host samples, use a shared double clock, quantize with bounded rounding and leave strength under the existing filters. This keeps fractional bit depth and the exact clock in Hz. |
| Envelope filter, Unmask and vowels | [ResEQ2][ResEQ2] [XRegion][XRegion] [Isolator3][Isolator3] [Lowpass2][Lowpass2] [Highpass2][Highpass2] | Keep envelope tracking, the sub-keyed bell and smooth motion between vowel resonances. None of these controls depends on a fixed equalizer band. |
| Modal resonator and phase dispersion | [PhaseNudge][PhaseNudge] [ResEQ2][ResEQ2] | Keep pitch-tracked modal pairs and overlapping note tails, plus the tunable four-to-eight-stage all-pass cascade. |
| Front-to-back placement | [Distance3][Distance3] [Slew4][Slew4] | Keep early reflections and precedence timing. Fix the always-on absorption at centre. Air loss now fades in on the distant side. |
| Convolution and Black Hole | [Galactic][Galactic] [Galactic3][Galactic3] [MatrixVerb][MatrixVerb] [Verbity2][Verbity2] [kCathedral5][kCathedral5] [Chamber2][Chamber2] [Dattorro][Dattorro] | Preserve user impulse loading and a separate eight-line modulated reverb with decay in seconds, independent damping and infinite hold. The reference networks use different size, regeneration and diffusion controls. |
| Pre-delay, width and Haas | [PurestEcho][PurestEcho] [Doublelay][Doublelay] [ADT][ADT] [Wider][Wider] [SweetWide][SweetWide] [SampleDelay][SampleDelay] | Retain the 22 ms timing crossfades and opposing side taps. Mono summing cancels the widening component. |
| BBD chorus and ensemble | [ChorusEnsemble][ChorusEnsemble] [StereoChorus][StereoChorus] [StereoEnsemble][StereoEnsemble] | Keep clock-linked bandwidth, companding, the wet oversampler and dedicated low crossover. |
| Multiband dynamics and ducking | [StoneFireComp][StoneFireComp] [Dynamics4][Dynamics4] [VariMu][VariMu] [Pressure6][Pressure6] [Point][Point] | Retain three linked stereo bands, independent upward and downward gain and a separate sub-keyed or note-triggered ducker. |
| Bass mono and organic bus | [Elliptical][Elliptical] [Sidepass][Sidepass] [TexturizeMS][TexturizeMS] | Retain the matched mid all-pass and side high-pass, the optional 120 Hz anchor and voice-gated thermal floor. |
| Output filter, DC cleanup and exciter | [BiquadHiLo][BiquadHiLo] [Infrasonic][Infrasonic] [Ultrasonic][Ultrasonic] [Exciter][Exciter] [Air3][Air3] | Preserve the resonant master sweep and oversampled high-band exciter. A permanent high-order cut would also change the clean path. |
| Gain, guard, clipper and output | [PurestGain][PurestGain] [Average][Average] [Console8BussOut][Console8BussOut] [ADClip9][ADClip9] [ClipOnly2][ClipOnly2] [FinalClip][FinalClip] | Preserve the existing stereo-linked protection, 4× antialiased clip curve, selectable ceiling and true-peak stage. An additional clip stage changes the onset and recovery of limiting. |
| Word length and silence | [DitherFloat][DitherFloat] [VinylDither][VinylDither] [Dark][Dark] | Leave the floating-point instrument output undithered. Keep deliberate quantization inside Crush and output silence on idle. |

## Implementation and credits

The two adaptations are in `Source/dsp/Ruin.h`. `Source/dsp/Space.h` contains the independent Z-Axis fix. The [copyright notices and full MIT license](../Notices/Airwindows.txt) accompany the bundles. The upstream processor wrappers, random dither and final clipping stages are excluded. No parameter, program number or host latency setting changed.

## Measurements

The tests use the shipping processing code at 48 kHz. Neither the signal generator nor the meter adds noise. The high-frequency probes are offline measurements.

| Probe | 2.1.2 | 2.1.3 |
|---|---:|---:|
| VHS residual at 10.9 kHz | −48.2 dBc | −139.0 dBc |
| VHS residual at 17.5 kHz | −16.4 dBc | −99.2 dBc |
| VHS fundamental at 60 Hz | −5.12 dBFS | −5.12 dBFS |
| Crush largest absolute step | 0.2518 | 0.2035 |
| Crush 930 Hz fundamental | −4.62 dBFS | −4.64 dBFS |

VHS used a sine at 0.65 peak, 55% Age and zero Wow, Flutter and Drift. After 200 ms of settling, the test removes a best-fit fundamental from a 100 ms window. Residual power includes all remaining bins relative to the tone. At these two high frequencies every higher harmonic is above Nyquist. A figure for one folded harmonic alone would miss other audible products. The 60 Hz check measures the fundamental separately.

Crush used the same peak amplitude, 930 Hz, 16 bits, a 7,800 Hz hold clock, 48% Pre, 62% Post and 100% wet. This isolates the edge behaviour at Radio Viola's clock and filter settings. The preset itself uses fewer bits and a lower wet mix. With both filters at zero the hard hold remains available.

The VESSEL test executable includes these checks in groups 3 and 5. The latter also tests centred Z-Axis, left-only impulse isolation and tape timing at 44.1, 48, 88.2, 96 and 192 kHz. Repeating the impulse in 13- and 512-sample blocks gave identical results. The [build instructions](2.1-audio.md#reproducing-the-checks) cover the remaining tests.

[ADClip9]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ADClip9/ADClip9Proc.cpp
[ADT]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ADT/ADTProc.cpp
[Acceleration2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Acceleration2/Acceleration2Proc.cpp
[Air3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Air3/Air3Proc.cpp
[AutoPan]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/AutoPan/AutoPanProc.cpp
[Average]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Average/AverageProc.cpp
[BassDrive]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/BassDrive/BassDriveProc.cpp
[BassKit]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/BassKit/BassKitProc.cpp
[Baxandall3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Baxandall3/Baxandall3Proc.cpp
[BiquadHiLo]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/BiquadHiLo/BiquadHiLoProc.cpp
[BiquadNonLin]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/BiquadNonLin/BiquadNonLinProc.cpp
[BitGlitter]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/BitGlitter/BitGlitterProc.cpp
[Chamber2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Chamber2/Chamber2Proc.cpp
[ChorusEnsemble]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ChorusEnsemble/ChorusEnsembleProc.cpp
[ClipOnly2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ClipOnly2/ClipOnly2Proc.cpp
[Coils2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Coils2/Coils2Proc.cpp
[Console8BussOut]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Console8BussOut/Console8BussOutProc.cpp
[Dark]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Dark/DarkProc.cpp
[DarkNoise]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DarkNoise/DarkNoiseProc.cpp
[Dattorro]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Dattorro/DattorroProc.cpp
[DeCrackle]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeCrackle/DeCrackleProc.cpp
[DeHiss]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeHiss/DeHissProc.cpp
[DeRez]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeRez/DeRezProc.cpp
[DeRez2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeRez2/DeRez2Proc.cpp
[DeRez3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeRez3/DeRez3Proc.cpp
[DeRez4]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeRez4/DeRez4Proc.cpp
[DeRez5]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DeRez5/DeRez5Proc.cpp
[Density3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Density3/Density3Proc.cpp
[Distance3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Distance3/Distance3Proc.cpp
[DitherFloat]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DitherFloat/DitherFloatProc.cpp
[Doublelay]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Doublelay/DoublelayProc.cpp
[DubSub2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/DubSub2/DubSub2Proc.cpp
[Dubly3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Dubly3/Dubly3Proc.cpp
[Dynamics4]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Dynamics4/Dynamics4Proc.cpp
[Echojam]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Echojam/EchojamProc.cpp
[Elliptical]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Elliptical/EllipticalProc.cpp
[Exciter]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Exciter/ExciterProc.cpp
[FathomFive]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/FathomFive/FathomFiveProc.cpp
[FinalClip]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/FinalClip/FinalClipProc.cpp
[Flutter2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Flutter2/Flutter2Proc.cpp
[Galactic]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Galactic/GalacticProc.cpp
[Galactic3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Galactic3/Galactic3Proc.cpp
[Gatelope]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Gatelope/GatelopeProc.cpp
[GlitchShifter]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/GlitchShifter/GlitchShifterProc.cpp
[HardVacuum]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/HardVacuum/HardVacuumProc.cpp
[Highpass2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Highpass2/Highpass2Proc.cpp
[HipCrush]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/HipCrush/HipCrushProc.cpp
[Infrasonic]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Infrasonic/InfrasonicProc.cpp
[IronOxideClassic2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/IronOxideClassic2/IronOxideClassic2Proc.cpp
[Isolator3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Isolator3/Isolator3Proc.cpp
[Lowpass2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Lowpass2/Lowpass2Proc.cpp
[MatrixVerb]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/MatrixVerb/MatrixVerbProc.cpp
[Noise]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Noise/NoiseProc.cpp
[OrbitKick]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/OrbitKick/OrbitKickProc.cpp
[Pafnuty2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Pafnuty2/Pafnuty2Proc.cpp
[PhaseNudge]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PhaseNudge/PhaseNudgeProc.cpp
[PitchDelay]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PitchDelay/PitchDelayProc.cpp
[Point]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Point/PointProc.cpp
[PowerSag2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PowerSag2/PowerSag2Proc.cpp
[Pressure6]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Pressure6/Pressure6Proc.cpp
[PurestEcho]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PurestEcho/PurestEchoProc.cpp
[PurestGain]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PurestGain/PurestGainProc.cpp
[PurestSaturation]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/PurestSaturation/PurestSaturationProc.cpp
[ResEQ2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ResEQ2/ResEQ2Proc.cpp
[RingModulator]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/RingModulator/RingModulatorProc.cpp
[SampleDelay]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/SampleDelay/SampleDelayProc.cpp
[Sidepass]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Sidepass/SidepassProc.cpp
[Sinew]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Sinew/SinewProc.cpp
[SingleEndedTriode]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/SingleEndedTriode/SingleEndedTriodeProc.cpp
[Slew4]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Slew4/Slew4Proc.cpp
[SoftClock3]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/SoftClock3/SoftClock3Proc.cpp
[SoftGate]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/SoftGate/SoftGateProc.cpp
[Spiral2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Spiral2/Spiral2Proc.cpp
[StereoChorus]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/StereoChorus/StereoChorusProc.cpp
[StereoEnsemble]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/StereoEnsemble/StereoEnsembleProc.cpp
[StoneFireComp]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/StoneFireComp/StoneFireCompProc.cpp
[SweetWide]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/SweetWide/SweetWideProc.cpp
[TapeBias]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/TapeBias/TapeBiasProc.cpp
[TapeDelay2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/TapeDelay2/TapeDelay2Proc.cpp
[TapeDust]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/TapeDust/TapeDustProc.cpp
[Texturize]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Texturize/TexturizeProc.cpp
[TexturizeMS]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/TexturizeMS/TexturizeMSProc.cpp
[ToTape6]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ToTape6/ToTape6Proc.cpp
[ToTape8]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ToTape8/ToTape8Proc.cpp
[ToTape9]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ToTape9/ToTape9Proc.cpp
[ToneSlant]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ToneSlant/ToneSlantProc.cpp
[TremoSquare]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/TremoSquare/TremoSquareProc.cpp
[Tremolo]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Tremolo/TremoloProc.cpp
[Tube2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Tube2/Tube2Proc.cpp
[Ultrasonic]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Ultrasonic/UltrasonicProc.cpp
[VariMu]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/VariMu/VariMuProc.cpp
[Verbity2]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Verbity2/Verbity2Proc.cpp
[VinylDither]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/VinylDither/VinylDitherProc.cpp
[VoiceOfTheStarship]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/VoiceOfTheStarship/VoiceOfTheStarshipProc.cpp
[Wider]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/Wider/WiderProc.cpp
[XRegion]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/XRegion/XRegionProc.cpp
[ZAcidLowpass]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/ZAcidLowpass/ZAcidLowpassProc.cpp
[kCathedral5]: https://github.com/airwindows/airwindows/blob/6d87013e5091dbc907af7d62ab9451c0afb44b6e/plugins/LinuxVST/src/kCathedral5/kCathedral5Proc.cpp

## Repeating the small-buffer test on macOS

Build the AU and the probe locally, then pass the absolute path of a trusted VESSEL component and a factory patch name. This loads the specified component in the test process. It does not change the host's buffer or open an audio device.

```sh
source "$HOME/.local/share/audio-dev/env"
xcrun clang++ -O3 -std=c++17 -fobjc-arc tools/VesselAUTime.mm -framework AudioToolbox -framework Cocoa -o build/VesselAUTime
build/VesselAUTime "$HOME/Library/Audio/Plug-Ins/Components/VESSEL.component" 'Tuned Rain'
```

The probe plays overlapping six-note chords at full velocity for 4,096 blocks of 64 samples after a warm-up. It reports elapsed time and CPU time on the calling thread separately. A long elapsed time with a small thread time means the thread spent time off CPU. This can include preemption and waiting. An offline test cannot reproduce a specific Live set, device driver or real-time audio scheduling.

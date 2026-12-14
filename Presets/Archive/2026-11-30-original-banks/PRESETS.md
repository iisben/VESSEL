# VESSEL factory bank

96 presets by iisben, generated from `Presets/FactoryBank.xml`. Every number in the QA columns is measured by `VesselCheck check`; `tools/presets_md.py` refreshes them.

- **Loudness** is BS.1770-4 integrated, target −16 LUFS. 25 of the 96 are within 1 dB of it; the others are mostly quieter (mean −18.9).
- **TP** is true peak in dBTP at the audition velocity. **Stress TP** is with velocity, mod wheel and aftertouch all at maximum.
- **Vel / MW / AT** are how far each source moves the timbre, in dB of level-normalised 1/3-octave spectrum (shape, movement or frame-to-frame flux). The pass mark is 1 dB (missed by the wheel on Warship Bloom, and just missed by pressure on Gravity Well and Frozen Planet).
- Amounts are the share of the destination's full range that the source sweeps at maximum.
- **Macros** are listed after each description in knob order: 1 tone, 2 motion, 3 dirt, 4 weight, 5 signature, 6 texture, 7 space, 8 transform. Each one changes the timbre by at least 1 dB and is loudness-matched, except at least one macro on Pressure Floor, Iron Lung, Ghost Reese, Cold Cathedral, Skin Ritual and Abyssal Drop (timbre) and Razor Wire (level).

## Init

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Init Vessel** | Clean, Static | Ladder A Cutoff +20%, Sub Weight +20% | WT Morph +30% | Ladder A Res +25% | −19.6 | −10.0 | −9.0 | 3.1 / 2.9 / 1.3 |

- **Init Vessel**: The engine's defaults: sub stack, saw-ish table through the ladders, a little drone, dust and tape. Expression lightly routed so every patch starts playable. *Macros: Tone · Motion · Drive · Weight · Morph · Dust · Space · Bloom.*

## Sub

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Undertow** | Dark, Mono, Heavy | Ladder A Cutoff +25%, Sub Weight +30% | Tube Drive +45% | Ladder A Res +35% | −16.9 | −3.8 | −1.7 | 3.6 / 6.8 / 1.2 |
| **Pressure Floor** | Clean, Mono, Heavy | Sub Weight +40%, Sub 1 Shape +15% | Tube Drive +50% | Sub 2 Level +45% | −16.5 | −7.3 | −4.3 | 3.1 / 7.6 / 2.5 |
| **Iron Lung** | Dirty, Mono, Aggressive | Tube Drive +30%, Sub 1 Shape +25% | Tube Drive +45%, Bias Sag +50% | Post Tilt +40% | −15.5 | −3.6 | −3.8 | 5.4 / 3.3 / 3.6 |
| **Black Tar** | Dark, Warm, Heavy | Ladder Env Amt +30%, Ladder A Cutoff +15% | WT Morph +35% | Drone Level +50% | −18.5 | −3.5 | −1.5 | 1.2 / 2.2 / 2.6 |
| **Low Prayer** | Soft, Warm, Vocal | Vowel +30%, Ladder A Cutoff +15% | WT Level +50% | Formant Shift +30%, Formant Res +30% | −20.6 | −5.1 | −3.4 | 2.5 / 6.0 / 3.4 |
| **Tremor** | Pulsing, Dark, Mono | Sub Weight +30%, Drone Tone +20% | WT Level +50% | Tube Drive +50% | −16.4 | −1.7 | −1.0 | 3.1 / 2.5 / 7.6 |
| **Tape Sub Drop** | Tape, Lo-Fi, Mono | Start Time −30%, Ladder A Cutoff +20% | Tube Drive +40%, Wow +50% | Sub Weight +40% | −16.8 | −2.2 | −1.0 | 1.1 / 5.6 / 1.9 |
| **Reese Undercurrent** | Detuned, Dark, Heavy | Ladder B Cutoff +25%, Ladder Drive +30% | Ladder A Cutoff +30%, WT Drift +50% | MB Depth +50% | −16.8 | −1.0 | −1.0 | 2.0 / 3.8 / 3.2 |

- **Undertow**: A legato sub stack under a warm analog ladder saw that stays closed until you dig in, its cutoff wandering on its own. Velocity opens the ladder and thickens the sub; the wheel leans on the tube; pressure lifts resonance. *Macros: Harmonics · Throb · Heat · Depth · Scan · Tape · Room · Undertow.*
- **Pressure Floor**: A pure, played-pitch sine sub with a 909-style knock on every attack and a long tail. Harder hits add harmonic weight and length; the wheel drives the tube; pressure adds the octave below. *Macros: Harmonics · Throb · Heat · Depth · Knock · Tape · Room · Earthquake.*
- **Iron Lung**: A square-leaning sub through a bias-starved tube, an idling V8 growl riding on top and breathing slowly. Velocity bites harder; the wheel drives the tube and sags the supply; pressure tilts it bright. *Macros: Harmonics · Throb · Heat · Depth · Engine · Tape · Room · Iron Lung.*
- **Black Tar**: A sub and a sub-octave table that churns slowly from sine toward grit under a closed ladder, with a rumble drone ducked by the sub. Velocity opens the envelope; the wheel morphs the table; pressure raises the rumble. *Macros: Harmonics · Throb · Heat · Depth · Churn · Tape · Room · Tar Pit.*
- **Low Prayer**: Polyphonic sub pads with a hummed vocal table sung through cello-body formants. Velocity moves the vowel; the wheel brings the voice up; pressure shifts the formants up and sharpens them. *Macros: Harmonics · Throb · Heat · Depth · Vowel · Tape · Room · Congregation.*
- **Tremor**: A tempo-locked eighth-note pulse in the sub's saturation and a sputtering growl gated on the same beat, under a pumping dark drone. Velocity deepens the grit; the wheel brings in a saw; pressure drives the tube. *Macros: Harmonics · Throb · Heat · Depth · Sputter · Tape · Room · Aftershock.*
- **Tape Sub Drop**: The tape motor spins up on the first note and winds down when you let go, under a sine that shows its saw as it opens. Velocity snaps the start; the wheel drives the tube and adds wow; pressure thickens the sub. *Macros: Harmonics · Throb · Heat · Depth · Reveal · Tape · Room · Tape Death.*
- **Reese Undercurrent**: A true reese table drifting through parallel ladders, its phase and its frame both sweeping slowly over a sine sub. Velocity opens ladder B; the wheel opens ladder A and widens the drift; pressure squeezes the multiband. *Macros: Harmonics · Throb · Heat · Depth · Phase · Tape · Room · Riptide.*

## Bass

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Grinder** | Aggressive, Dirty, Mono | Ladder Env Amt +35%, Tube Drive +20% | Crush Mix +50% | Ladder A Res +30% | −16.2 | −2.9 | −1.9 | 3.4 / 1.4 / 2.1 |
| **Wet Concrete** | Dark, Metallic, Mono | Ladder A Cutoff +30%, Sub Weight +20% | Space Mix +50% | WT Morph −40% | −17.9 | −1.0 | −1.9 | 5.6 / 4.8 / 6.4 |
| **Hollow Pulse** | Hollow, Pulsing, Mono | WT Pulse Width +25%, Ladder A Cutoff +15% | Ladder A Res +40% | Ladder A Cutoff +35%, WT PWM Depth +35% | −16.9 | −1.7 | −1.0 | 1.9 / 1.5 / 1.7 |
| **Vinyl Slab** | Lo-Fi, Warm, Noisy | Ladder A Cutoff +30%, Sub Weight +20% | Crackle +50% | Sample Rate −40% | −17.2 | −3.0 | −1.7 | 1.5 / 3.2 / 6.1 |
| **Gutter Wobble** | Pulsing, Dirty, Aggressive | Ladder Drive +40%, Ladder A Cutoff +15% | Ladder A Res +30%, LFO 1 Warp +60% | Formant Mix +50% | −17.6 | −1.9 | −1.8 | 6.1 / 3.9 / 5.8 |
| **Ghost Reese** | Detuned, Cold, Wide | Ladder A Cutoff +20%, WT Drift +20% | Ladder A Cutoff +35%, Ladder B Cutoff +35% | Ladder A Res +40%, Flutter +50% | −17.7 | −2.5 | −1.3 | 2.3 / 2.8 / 1.9 |
| **Static Bite** | Glitch, Lo-Fi, Mono | Ladder A Cutoff +30%, Ladder Env Amt +20% | Tube Drive +45%, Bit Depth −25% | Sample Rate −35% | −18.9 | −2.2 | −1.0 | 3.1 / 1.5 / 1.4 |
| **Velvet Mud** | Warm, Soft, Dark | Follower Depth +40%, Ladder A Cutoff +30% | Follower Base +30%, WT Morph +15% | Follower Res +50%, Ladder Drive +85% | −16.3 | −1.8 | −1.0 | 5.1 / 1.8 / 1.8 |
| **Skin Ritual** (resonator: Membrane) | Heavy, Dark, Haunted | Res Brightness +40%, Res Strike +25% | Tube Drive +45%, Res Decay +40% | Post Tilt +35%, Res Stiffness +45% | −18.5 | −2.4 | −1.3 | 4.0 / 24.0 / 3.5 |
| **Feedback Hydra** | Aggressive, Dirty, Heavy | FM Env +40%, Ladder Env Amt +20% | FM Index +35%, Ladder A Cutoff +20% | FM Feedback +45%, Tube Drive +30% | −17.9 | −2.4 | −1.0 | 4.1 / 6.0 / 4.1 |

- **Grinder**: A roaring growl table into a pentode, half-crushed, with a snappy resonant envelope. Velocity widens the envelope and drive; the wheel crushes harder; pressure adds resonance. *Macros: Growl · Motion · Grit · Weight · Roar · Dust · Width · Meat Grinder.*
- **Wet Concrete**: Grit table resonating in a concrete pipe. Velocity opens the ladder; the wheel floods the pipe; pressure pulls the table back toward the vox frame. *Macros: Growl · Motion · Grit · Weight · Pipe · Dust · Width · Flood.*
- **Hollow Pulse**: A classic analog pulse with fast PWM and a sixteenth-note filter pulse. Velocity narrows the pulse; the wheel adds resonance; pressure opens the ladder and deepens the PWM. *Macros: Growl · Motion · Grit · Weight · Pulse · Dust · Width · Overdrive.*
- **Vinyl Slab**: An upright-bass table through 11 kHz crunch, with record noise that breathes with the playing. Velocity opens the ladder; the wheel adds crackle; pressure drops the sample rate. *Macros: Growl · Motion · Grit · Weight · Upright · Dust · Width · Dusty Crate.*
- **Gutter Wobble**: An eighth-note wobble through the ladder, the formant vowel and a monster growl table at once, into a pentode. Velocity drives the ladder; the wheel adds resonance and warps the wobble shape; pressure brings in the voice. *Macros: Growl · Motion · Grit · Weight · Vowel · Dust · Width · Monster.*
- **Ghost Reese**: A dual-saw reese with heavy drift and flutter, widened above 350 Hz only. Velocity opens the ladder; the wheel opens both ladders; pressure adds resonance and flutter. *Macros: Growl · Motion · Grit · Weight · Detune · Dust · Width · Phantom.*
- **Static Bite**: Crushed bass that stutters on the sixteenths. Velocity opens the ladder; the wheel drives the tube and drops bits; pressure drops the sample rate. *Macros: Growl · Motion · Grit · Weight · Stutter · Dust · Width · Glitch Out.*
- **Velvet Mud**: A warm tube-organ table through an envelope-following wah that opens with your dynamics, into soft tape. Velocity deepens the wah; the wheel lifts the wah and fattens the table; pressure makes the wah resonate. *Macros: Growl · Motion · Grit · Weight · Wah · Dust · Width · Quicksand.*
- **Skin Ritual**: A struck drum skin over a clean sine sub: membrane partials with a one-shot pitch drop on every hit, while the sub stays outside the resonator. Velocity brightens the skin and hits harder; the wheel drives the tube and lets the skin ring; pressure tilts it bright and detunes the partials. *Macros: Growl · Motion · Grit · Weight · Skin · Dust · Width · War Drum.*
- **Feedback Hydra**: A snarling FM bass: a saw table phase-bent by a unison operator whose own feedback turns it into a rasp, a wobble in the index on the eighth notes, and a clean sine sub kept out of it. Velocity bites the attack; the wheel is the growl (the index); pressure is the snarl (feedback). *Macros: Growl · Motion · Grit · Weight · Index · Dust · Width · Hydra.*

## Pad

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Concrete Hymn** | Dark, Evolving, Wide | Ladder A Cutoff +25%, WT Morph +15% | Space Mix +40% | Post Tilt +35%, Drone Motion +50% | −17.6 | −5.2 | −9.9 | 2.2 / 1.9 / 4.2 |
| **Liminal Freeze** | Huge, Airy, Static | WT Morph +30%, Ladder A Cutoff +15% | Hole Damping −40%, Hole Decay +40% | Z Depth +50% | −18.5 | −7.8 | −5.5 | 3.5 / 1.4 / 2.1 |
| **Broken VHS Choir** | Vocal, Tape, Haunted | Formant Shift +30%, Ladder A Cutoff +15% | Tube Drive +45%, Wow +40% | Post Tilt +35%, Formant Res +30% | −19.4 | −9.0 | −1.7 | 5.4 / 2.5 / 2.5 |
| **Cold Cathedral** | Cold, Bright, Wide | Ladder A Cutoff +20%, WT Pulse Width +15% | Exciter Amount +50% | Ladder A Res +45%, WT PWM Depth +40% | −19.9 | −9.1 | −8.3 | 2.0 / 2.0 / 1.4 |
| **Ash Garden** | Warm, Evolving, Soft | Ladder A Cutoff +20%, WT Morph +15% | Grain Mix +50% | Grain Pitch +25%, Grain Spray +50% | −19.8 | −9.2 | −6.3 | 4.8 / 3.6 / 2.8 |
| **Sodium Lights** | Detuned, Wide, Lo-Fi | Crush Mix +30%, Ladder A Cutoff +20% | Ladder A Cutoff +30%, WT Drift +40% | Tube Drive +45%, Haas Width +50% | −19.5 | −7.8 | −1.0 | 2.1 / 1.3 / 3.0 |
| **Requiem Machine** | Haunted, Metallic, Dark | WT Morph −30%, Ladder A Cutoff +20% | Space Mix +40%, Drone Tone +40% | Formant Shift +40% | −18.2 | −7.7 | −6.9 | 6.5 / 7.8 / 2.7 |
| **Mourning Glass** | Cold, Airy, Intimate | Exciter Amount +40%, Ladder A Cutoff +20% | WT Morph +30% | Tube Drive +45%, Hole Mix +30% | −21.1 | −10.6 | −1.9 | 4.2 / 4.1 / 3.4 |
| **Cathedral Wire** (resonator: String) | Evolving, Metallic, Wide, Haunted | Res Brightness +35%, Res Input +30% | Post Tilt +35%, Res Stiffness +50% | Tube Drive +45%, Res Position +30% | −18.9 | −8.6 | −1.4 | 4.3 / 3.2 / 4.0 |

- **Concrete Hymn**: A slow sung 'ah' and a drone inside a concrete pipe and a long black hole, cello-bodied. Velocity opens the ladder; the wheel floods the pipe; pressure tilts it bright and stirs the drone. *Macros: Bloom · Drift · Warmth · Depth · Choir · Haze · Space · Requiem.*
- **Liminal Freeze**: A 42-second black hole holding a cloudy, slowly morphing table and a held drone; the tape winds down when you let go. Velocity morphs the table; the wheel brightens and lengthens the hole; pressure pulls it forward. *Macros: Bloom · Drift · Warmth · Depth · Morph · Haze · Space · Frozen Time.*
- **Broken VHS Choir**: A digital choir on a stretched tape with sagging bias; the vowel drifts on its own. Velocity shifts the formants; the wheel drives the tube and bends the tape; pressure tilts it bright and sharpens the vowels. *Macros: Bloom · Drift · Warmth · Depth · Vowel · Haze · Space · Rewind.*
- **Cold Cathedral**: A bright 80s pulse table with slow PWM, open ladders, excited air and a bright, undamped hall with a faint octave-up shimmer of grains. Velocity opens the ladder; the wheel adds air; pressure adds resonance and deepens the PWM. *Macros: Bloom · Drift · Warmth · Depth · Pulse Width · Haze · Space · Aurora.*
- **Ash Garden**: A hazy table slowly drawn from soft to bright under an octave-up grain shimmer. Velocity opens the ladder; the wheel brings up the grains; pressure lifts the shimmer another octave and scatters it. *Macros: Bloom · Drift · Warmth · Depth · Shimmer · Haze · Space · Bloom Field.*
- **Sodium Lights**: Twin detuned saws drifting heavily through a light crush and old tape, under a warm, resonant lowpass that moves slowly. Velocity adds crush; the wheel opens the ladder and drifts further; pressure drives the tube and widens. *Macros: Bloom · Drift · Warmth · Depth · Detune · Haze · Space · Streetlight.*
- **Requiem Machine**: A struck-metal table ringing in a water tank, with cello-bodied formants that random-walk. Velocity morphs the table; the wheel floods the tank and brightens the drone; pressure shifts the formants. *Macros: Bloom · Drift · Warmth · Depth · Metal · Haze · Space · Last Rites.*
- **Mourning Glass**: Additive glass partials that slowly re-voice themselves, with excited air and a shimmering phase warp, close-miked. Velocity adds air; the wheel morphs the table; pressure drives the tube and sends it into the hall. *Macros: Bloom · Drift · Warmth · Depth · Partials · Haze · Space · Shatter.*
- **Cathedral Wire**: Sympathetic strings an octave up, never plucked hard, only bowed by the drone and the dust; the bowing point wanders slowly, sweeping the strings' comb like a phaser, and a shimmer fades in. Velocity brightens the strings and bows harder; the wheel tilts it bright and stretches the partials; pressure drives the tube and moves the bow. *Macros: Bloom · Drift · Warmth · Depth · Bow Point · Haze · Space · Sanctum.*

## Drone

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Black Infinity** | Huge, Static, Dark | Drone Tone +30%, Ladder A Cutoff +15% | Post Tilt +35%, Drone Spread +50% | Tube Drive +50%, Hole Motion +50% | −19.7 | −8.2 | −1.8 | 5.2 / 3.4 / 3.4 |
| **Transformer Hum** | Noisy, Lo-Fi, Static | Hum +30%, Drone Tone +20% | Drone Tone +45%, Tape Hiss +30% | Tube Drive +45%, Bias Sag +40% | −18.0 | −8.4 | −5.4 | 2.2 / 2.8 / 2.8 |
| **Sunken Bell** | Metallic, Haunted, Evolving | Drone Tone +40%, WT Morph −20% | Space Mix +40% | Vowel +50% | −18.7 | −6.7 | −5.6 | 4.4 / 9.7 / 1.3 |
| **Pressure Ritual** | Pulsing, Dark, Heavy | Drone Tone +30%, Duck Depth +30% | Tube Drive +45%, Drone Motion +50% | Post Tilt +35%, Drone Level +30% | −20.0 | −9.1 | −3.7 | 3.8 / 4.1 / 4.0 |
| **Static Prayer** | Vocal, Evolving, Wide | Formant Shift +30%, Drone Tone +20% | Post Tilt +35%, Formant Res +40% | Tube Drive +45%, Drone Spread +40% | −18.6 | −5.9 | −1.0 | 5.5 / 2.6 / 4.0 |
| **Lake of Dust** | Noisy, Airy, Lo-Fi | Grain Pitch +25%, Grain Density +30% | Tube Drive +45%, Grain Size +40% | Post Tilt +35%, Tape Hiss +30% | −20.1 | −10.6 | −2.9 | 2.8 / 4.6 / 4.0 |

- **Black Infinity**: An infinite black hole holding a two-octave-down drone and a slowly turning spectral table. Velocity brightens the drone; the wheel tilts it bright and spreads the drone; pressure drives the tube and stirs the hole. *Macros: Glow · Churn · Heat · Abyss · Tone Wheel · Dust · Vastness · Infinity.*
- **Transformer Hum**: 60 Hz transformer buzz, tape hiss and dust over a dark drone on a sagging supply. Velocity raises the hum; the wheel brightens the drone and the hiss; pressure drives the tube and sags harder. *Macros: Glow · Churn · Heat · Abyss · Hum · Dust · Vastness · Overload.*
- **Sunken Bell**: A drowned bell table and water-tank modes ringing over a moving drone, the tank breathing on a drawn curve. Velocity brightens; the wheel floods the tank; pressure moves the vowel. *Macros: Glow · Churn · Heat · Abyss · Bell · Dust · Vastness · Drowning.*
- **Pressure Ritual**: A held drone pumped by every note, its tone stepping on the beat, a dark-matter growl underneath. Velocity brightens and deepens the pump; the wheel drives the tube and stirs the drone; pressure tilts it bright and lifts it. *Macros: Glow · Churn · Heat · Abyss · Pump · Dust · Vastness · Ritual.*
- **Static Prayer**: A wide drone and a many-vowelled voice table, sung through formants that drift through every vowel over twenty seconds. Velocity shifts the formants; the wheel tilts it bright and sharpens the formants; pressure drives the tube and spreads the drone. *Macros: Glow · Churn · Heat · Abyss · Vowel · Dust · Vastness · Revelation.*
- **Lake of Dust**: A dense, sprayed grain cloud over hiss, dust and a pale, airy table. Velocity pitches the grains up and thickens the cloud; the wheel drives the tube and lengthens the grains; pressure tilts it bright and raises the hiss. *Macros: Glow · Churn · Heat · Abyss · Grains · Dust · Vastness · Sandstorm.*

## Lead

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Witch Static** | Glitch, Lo-Fi, Aggressive | Bit Depth −25%, Ladder A Cutoff +20% | Stutter Chance +50% | Vowel +40% | −17.4 | −6.8 | −3.8 | 8.5 / 12.5 / 3.3 |
| **Sodium Lead** | Bright, Detuned, Wide | Ladder Env Amt +35%, Ladder A Cutoff +15% | Tube Drive +45%, Ladder A Res +35% | Post Tilt +35%, LFO 1 Rate +15% | −16.1 | −6.3 | −1.0 | 1.8 / 3.1 / 2.5 |
| **Choir of Wires** | Vocal, Metallic, Haunted | Vowel +35%, Ladder A Cutoff +15% | WT Morph +25% | Formant Shift +30%, Formant Res +30% | −16.6 | −8.5 | −9.3 | 5.8 / 2.2 / 3.8 |
| **Flesh Siren** | Aggressive, Dirty, Detuned | Tube Drive +30%, Ladder Env Amt +20% | WT Morph +30%, Ladder A Res +25% | WT Pulse Width +40% | −16.1 | −9.8 | −9.5 | 2.7 / 9.5 / 1.4 |
| **Tape Ghost** | Tape, Soft, Haunted | Tape Age −30%, WT Morph +15% | Tube Drive +40%, Wow +50% | Ladder A Cutoff +30% | −16.0 | −9.9 | −4.4 | 2.5 / 5.9 / 2.4 |
| **Argon Funeral** | Bright, Cold, Pulsing | Ladder A Cutoff +20%, Ladder Env Amt +20% | Tube Drive +45%, LFO 1 Warp +50% | Exciter Amount +50% | −17.8 | −10.1 | −2.7 | 9.2 / 4.5 / 2.5 |
| **Hollow Reed** (resonator: Tube) | Hollow, Vocal, Airy | Res Brightness +35%, Res Input +30% | Tube Drive +45%, Res Input +40% | Res Brightness +40%, Tape Hiss +40% | −16.8 | −9.9 | −1.0 | 4.0 / 4.0 / 7.5 |
| **Orbital Brass** | Huge, Warm, Bright | Ladder Env Amt +30%, FM Env +30% | FM Index +40%, Ladder A Cutoff +30% | FM Feedback +45%, Tube Drive +35% | −16.7 | −9.6 | −4.7 | 3.1 / 4.8 / 3.9 |

- **Witch Static**: A crushed robot-voice lead with dust, an I-vowel and sixteenth stutters; a glitch LFO chews the ladder. Velocity drops bits; the wheel stutters more; pressure moves the vowel. *Macros: Bite · Vibe · Heat · Body · Vowel · Breath · Space · Hex.*
- **Sodium Lead**: A legato vintage poly saw with PWM, a gentle vibrato and a little air. Velocity opens the envelope; the wheel drives the tube and adds resonance; pressure tilts it bright and speeds the vibrato. *Macros: Bite · Vibe · Heat · Body · Pulse Width · Breath · Space · Solo.*
- **Choir of Wires**: A talking voice table through formants and an old TV speaker. Velocity moves the vowel; the wheel morphs the voice; pressure shifts the formants up and sharpens them. *Macros: Bite · Vibe · Heat · Body · Vowel · Breath · Space · Possessed.*
- **Flesh Siren**: A gliding screamer table through a hot pentode and a sagging supply, with a resonant envelope. Velocity drives the tube; the wheel morphs the scream brighter and adds resonance; pressure narrows the pulse. *Macros: Bite · Vibe · Heat · Body · Scream · Breath · Space · Siren.*
- **Tape Ghost**: A soft flute on a warbling, worn tape, set back in the room. Velocity freshens the tape; the wheel warms it with the tube and adds wow; pressure opens the ladder. *Macros: Bite · Vibe · Heat · Body · Breath · Breath · Space · Haunting.*
- **Argon Funeral**: A hard-synced table gated by a sixteenth-note square in the ladder. Velocity opens the gate; the wheel drives the tube and skews the gate; pressure adds air. *Macros: Bite · Vibe · Heat · Body · Gate · Breath · Space · Afterglow.*
- **Hollow Reed**: A closed bore blown by breath: hiss and a soft saw drive the tube's odd harmonics, legato so the bore glides with the voice, and a breath tremolo fades in on long notes. Velocity brightens the reed and blows harder; the wheel drives the tube and adds breath; pressure opens the reed and the hiss. *Macros: Bite · Vibe · Heat · Body · Breath · Breath · Space · Shakuhachi.*
- **Orbital Brass**: Brass from a brass table with an operator in unison on top: the ladder swells open over a quarter second, the index rides the dynamics, and a horn vibrato arrives after a second of holding. Velocity sets how hard the attack speaks; the wheel is the dynamics (index and ladder); pressure adds rasp. *Macros: Bite · Vibe · Heat · Body · Index · Breath · Space · Orbit.*

## Keys

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Rotted Tines** | Warm, Lo-Fi, Intimate | Ladder Env Amt +40%, WT Morph +15% | WT Morph +30%, Wow +40% | Tube Drive +45%, Tape Saturation +40% | −20.4 | −7.7 | −3.8 | 1.4 / 3.3 / 3.7 |
| **Cassette Organ** | Tape, Hollow, Warm | WT Morph +20%, Ladder B Cutoff +15% | Space Mix +40%, Flutter +50% | Ladder A Cutoff +30% | −19.8 | −8.1 | −8.7 | 1.4 / 3.7 / 5.7 |
| **Hymn for Static** | Soft, Airy, Haunted | Formant Mix +30%, Ladder A Cutoff +20% | Hole Mix +30% | Vowel +40% | −21.6 | −10.4 | −9.5 | 2.1 / 2.6 / 3.7 |
| **Broken Celeste** | Metallic, Bright, Lo-Fi | Exciter Amount +40%, Ladder A Cutoff +20% | Bit Depth −30%, Crush Mix +40% | Space Mix +40% | −25.2 | −10.8 | −11.1 | 2.1 / 5.4 / 2.2 |
| **Drowned Bell** (resonator: Bell) | Haunted, Metallic, Cold | Res Brightness +40%, Res Strike +25% | Post Tilt +35%, Hole Mix +40% | Tube Drive +45%, Res Stiffness +50% | −16.4 | −5.6 | −3.0 | 6.1 / 3.7 / 8.2 |
| **Tine Memory** | Bright, Warm, Intimate | FM Env +45%, FM Decay +15% | FM Feedback +55%, Tube Drive +35% | FM Index +30%, FM Env +20% | −23.0 | −13.4 | −7.8 | 6.4 / 5.4 / 5.0 |
| **Ion Bell** | Metallic, Cold, Bright | FM Env +45%, FM Decay +20% | FM Fine +35%, Hole Mix +25% | FM Index +35%, FM Feedback +25% | −24.4 | −12.8 | −15.5 | 7.0 / 3.4 / 5.0 |
| **Temple Bowl** (resonator: Bowl) | Haunted, Metallic, Evolving | Res Strike +40%, Res Brightness +25% | Res Stiffness +50%, Post Tilt +30% | Res Input +40%, Res Brightness +25% | −16.3 | −3.3 | −2.3 | 10.8 / 4.7 / 11.4 |

- **Rotted Tines**: A classic electric-piano table with a bright, velocity-driven strike on worn tape. Velocity opens the strike and the table; the wheel morphs the tines and adds wow; pressure drives the tube and the tape. *Macros: Shine · Wobble · Warmth · Body · Tine · Tape · Room · Memory.*
- **Cassette Organ**: A drawbar organ table through a cassette shell, no attack, no decay. Velocity morphs the stops; the wheel pushes it into the shell and adds flutter; pressure opens the ladder. *Macros: Shine · Wobble · Warmth · Body · Drawbar · Tape · Room · Chapel.*
- **Hymn for Static**: Soft vintage-sampler choir keys with a faint formant body in a medium hall. Velocity brings up the body; the wheel sends to the hall; pressure moves the vowel. *Macros: Shine · Wobble · Warmth · Body · Choir · Tape · Room · Vespers.*
- **Broken Celeste**: A crushed music-box bell through a tiny TV speaker. Velocity adds sparkle; the wheel drops bits and crushes harder; pressure fills the speaker. *Macros: Shine · Wobble · Warmth · Body · Crush · Tape · Room · Music Box.*
- **Drowned Bell**: A church bell as seven struck modes (hum, prime, tierce, quint, nominal) ringing on after the key under worn tape; a slow wow fades in while you hold. Velocity brightens and hardens the strike; the wheel tilts it bright and floods the hall; pressure drives the tube and bends the partials out of tune. *Macros: Shine · Wobble · Warmth · Body · Strike · Tape · Room · Tolling.*
- **Tine Memory**: An electric piano from one operator: a sine body with a fourteen-times tine that flashes on the attack and dies in half a second, warmed by a triode and widened a little. Velocity strikes the tine harder; the wheel adds bark (operator feedback) and drive; pressure brings the tine back while you hold. *Macros: Shine · Wobble · Warmth · Body · Tine · Tape · Room · Reverie.*
- **Ion Bell**: The classic inharmonic FM bell: a sine bent at three and a half times its pitch, the index decaying with the ring so the clang settles into a pure tone, key-tracked so high notes stay glassy. Velocity strikes the clang harder; the wheel detunes the operator for slow beating; pressure holds the clang open. *Macros: Shine · Wobble · Warmth · Body · Clang · Tape · Room · Ionosphere.*
- **Temple Bowl**: A singing bowl: the ring modes of a thin bowl wall, each split into a slow-beating pair, struck softly and then rubbed by a hummed vocal table so it keeps singing while you hold. Velocity strikes harder; the wheel widens the beating and tilts it bright; pressure rubs harder. *Macros: Shine · Wobble · Warmth · Body · Rub · Tape · Room · Om.*

## Pluck

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Glass Splinter** | Bright, Cold, Metallic | Tube Drive +35%, Ladder A Cutoff +30% | WT Morph +40%, Ladder A Res +40% | Hole Mix +40% | −23.1 | −5.1 | −4.1 | 2.1 / 4.7 / 7.4 |
| **Dust Pluck** | Lo-Fi, Noisy, Dark | Ladder A Cutoff +30%, Ladder Env Amt +20% | Crackle +50% | Crush Mix +40% | −23.9 | −6.0 | −4.5 | 2.2 / 6.0 / 1.6 |
| **Hollow Drip** | Hollow, Wide, Soft | WT Morph +25%, Ladder A Cutoff +20% | Z Depth +60% | Ladder A Res +50%, Post Tilt +40% | −24.5 | −7.3 | −6.5 | 3.9 / 1.2 / 2.9 |
| **Stutter Shard** | Glitch, Pulsing, Bright | Tube Drive +35%, Grain Reverse +40% | Stutter Chance +40% | Grain Pitch +15% | −24.1 | −8.8 | −6.5 | 1.4 / 4.6 / 3.1 |
| **Iron Strings** (resonator: String) | Metallic, Bright, Intimate | Res Brightness +35%, Res Strike +30% | Res Position +30%, Res Stiffness +50% | Tube Drive +45%, Res Decay +35% | −19.6 | −4.9 | −3.2 | 3.5 / 3.1 / 16.1 |
| **Bone Marimba** (resonator: Bar) | Warm, Hollow, Intimate | Res Brightness +40%, Res Strike +25% | Post Tilt +18%, Res Stiffness +50% | Tube Drive +45%, Res Decay +35% | −16.0 | −1.2 | −1.0 | 8.9 / 4.4 / 21.8 |

- **Glass Splinter**: A resonant chime pluck, wide and short. Velocity drives the tube and opens the ladder; the wheel morphs the chime and makes it ring; pressure adds hall. *Macros: Snap · Warble · Grit · Body · Ring · Dust · Echoes · Kaleidoscope.*
- **Dust Pluck**: A palm-muted guitar table through 12 kHz crunch and dust. Velocity opens the ladder; the wheel adds crackle; pressure crushes harder. *Macros: Snap · Warble · Grit · Body · Crackle · Dust · Echoes · Lo-Fi.*
- **Hollow Drip**: Glass-marimba drops set far back, with a long pre-delay. Velocity morphs the table; the wheel brings it forward; pressure adds resonance and lifts the top. *Macros: Snap · Warble · Grit · Body · Mallet · Dust · Echoes · Cavern.*
- **Stutter Shard**: Bright digital plucks shattered into 32nd-note stutters, some reversed. Velocity drives the tube and reverses more grains; the wheel stutters more; pressure pitches the grains up. *Macros: Snap · Warble · Grit · Body · Stutter · Dust · Echoes · Shatter.*
- **Iron Strings**: A steel string plucked by a short saw blip: a Karplus-Strong waveguide with a little stiffness, so the upper partials stretch like piano wire, and a slow wander in its brightness. Velocity brightens the pluck and hits harder; the wheel moves the pluck toward the middle of the string and stretches the partials; pressure drives the tube and lets the string ring on. *Macros: Snap · Warble · Grit · Body · Pluck Point · Dust · Echoes · Harp of Iron.*
- **Bone Marimba**: A free-free bar struck by a tiny click, ringing at the bar's own 1 : 2.76 : 5.40 partials, with the strike point stepping across the bar on a sixteenth-note staircase so no two notes ring alike. Velocity hardens the mallet; the wheel tilts it bright and stretches the bar; pressure drives the tube and lengthens the ring. *Macros: Snap · Warble · Grit · Body · Mallet · Dust · Echoes · Ritual.*

## Texture

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Rain on Tin** | Noisy, Metallic, Evolving | Crackle +30%, Ladder A Cutoff +20% | Post Tilt +35%, Grain Spray +50% | Space Mix +40% | −20.9 | −9.3 | −9.8 | 3.6 / 3.0 / 1.8 |
| **Chapel Radio** | Lo-Fi, Vocal, Haunted | Vowel +30%, Ladder A Cutoff +20% | Hum +40% | Sample Rate −40% | −19.5 | −7.0 | −8.0 | 3.4 / 3.2 / 4.8 |
| **Breathing Walls** | Evolving, Soft, Airy | Follower Depth +30%, Ladder A Cutoff +20% | Follower Base +35%, Drone Motion +50% | Drone Tone +45%, Hole Size +30% | −17.9 | −6.6 | −5.9 | 4.2 / 3.0 / 3.6 |
| **Shattered Loop** | Glitch, Lo-Fi, Pulsing | Grain Stretch +30%, Ladder A Cutoff +20% | Stutter Chance +40% | Sample Rate −35%, Grain Reverse +50% | −19.8 | −7.6 | −7.4 | 4.4 / 8.6 / 2.9 |
| **Night Bus** | Detuned, Tape, Warm | Ladder A Cutoff +25%, WT Morph +15% | WT Morph +35%, Drift +50% | Z Depth +50% | −19.2 | −7.5 | −5.3 | 5.1 / 3.8 / 1.7 |
| **Ferro Field** | Metallic, Cold, Static | Ladder A Res +10%, Ladder A Cutoff +15% | Ladder B Cutoff +40% | Tube Drive +45%, Ladder Drive +40% | −19.8 | −9.1 | −1.0 | 4.0 / 2.4 / 3.8 |

- **Rain on Tin**: Bright crackle and a rippling metal table ringing in a water tank, through a sprayed grain cloud. Velocity adds crackle; the wheel tilts it bright and scatters the grains; pressure fills the tank. *Macros: Light · Swirl · Rust · Floor · Ripple · Static · Distance · Downpour.*
- **Chapel Radio**: A choir heard through a broken TV: a sung 'ah' table, formants, mains hum, hiss and an 8 kHz crunch. Velocity moves the vowel; the wheel raises the hum; pressure lowers the sample rate. *Macros: Light · Swirl · Rust · Floor · Vowel · Static · Distance · Lost Signal.*
- **Breathing Walls**: A breathing drone and a sighing voice table through an envelope-following filter, pumped by your notes, its base cutoff drawn by hand. Velocity deepens the follower; the wheel opens the follower and adds motion; pressure brightens the drone and grows the room. *Macros: Light · Swirl · Rust · Floor · Follower · Static · Distance · Exhale.*
- **Shattered Loop**: A transforming digital table cut into triplet-eighth stutters, half reversed and stretched, through a crusher. Velocity stretches; the wheel raises the chance; pressure drops the sample rate and reverses more. *Macros: Light · Swirl · Rust · Floor · Stutter · Static · Distance · Disintegrate.*
- **Night Bus**: Lowpassed, drifting vintage poly saws on a tired tape, heard from the back seat. Velocity opens the ladder; the wheel morphs the table and adds drift; pressure brings it closer. *Macros: Light · Swirl · Rust · Floor · Drift · Static · Distance · Last Stop.*
- **Ferro Field**: Ladders on the edge of self-oscillation, pinging off a hollow table. Velocity edges the resonance; the wheel tunes ladder B; pressure drives the tube and the ladders. *Macros: Light · Swirl · Rust · Floor · Resonance · Static · Distance · Magnetism.*

## FX

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Tape Stop Funeral** | Tape, Dark, Huge | Stop Time +30%, Ladder A Cutoff +20% | Post Tilt +35%, Wow +50% | Hole Mix +40% | −19.0 | −7.5 | −8.5 | 2.7 / 3.5 / 1.2 |
| **Black Hole Riser** | Huge, Evolving, Noisy | Ladder A Cutoff +30%, Drone Tone +20% | Hole Decay +40% | Tape Hiss +50% | −15.8 | −4.0 | −3.0 | 6.2 / 1.3 / 4.6 |
| **Signal Loss** | Glitch, Lo-Fi, Noisy | Tube Drive +35%, Bit Depth −35% | Sample Rate −30%, Wow +50% | Stutter Chance +50% | −18.8 | −7.6 | −5.9 | 3.3 / 1.8 / 4.3 |
| **Summoning** | Haunted, Vocal, Huge | Grain Pitch −25%, Ladder A Cutoff +20% | Vowel +50% | Formant Shift −30%, Hole Mix +35% | −20.3 | −9.0 | −6.0 | 3.2 / 2.5 / 3.8 |
| **Air Raid** | Aggressive, Pulsing, Dirty | Tube Drive +30%, Ladder A Cutoff +15% | WT Morph +35%, LFO 1 Rate +40% | Post Tilt +35%, Ladder A Res +35% | −15.4 | −5.8 | −4.2 | 6.9 / 11.7 / 4.3 |
| **Collapse** | Huge, Glitch, Dark | MB Depth +20%, Ladder A Cutoff +20% | Crush Mix +50%, Post Tilt +30% | Bit Depth −30%, MB Upward +40% | −17.8 | −5.3 | −4.1 | 4.9 / 3.1 / 2.4 |

- **Tape Stop Funeral**: A violin section that spins up out of silence and winds down when released. Velocity lengthens the stop; the wheel brightens it and adds wow; pressure sends to the hole. *Macros: Open · Chaos · Ruin · Floor · Tape · Static · Void · Funeral.*
- **Black Hole Riser**: A slow swell that rises over four bars as the ladder, the hole and a sweeping table all open. Velocity opens further; the wheel extends the decay; pressure raises the hiss. *Macros: Open · Chaos · Ruin · Floor · Sweep · Static · Void · Event.*
- **Signal Loss**: A noisy FM table on rotting tape with dropouts, a glitch LFO chewing the sample rate, grains breaking up. Velocity drives the tube and drops bits; the wheel drops the sample rate and adds wow; pressure breaks it up more. *Macros: Open · Chaos · Ruin · Floor · Dropout · Static · Void · Blackout.*
- **Summoning**: An octave-down grain choir of monks and formants in a 25-second hole. Velocity pitches the grains lower; the wheel moves the vowel; pressure darkens the formants and sends deeper. *Macros: Open · Chaos · Ruin · Floor · Choir · Static · Void · Invocation.*
- **Air Raid**: A squealing FM siren through a hot pentode on a slow pitch LFO and stretched tape. Velocity drives the tube; the wheel morphs the table and speeds the siren; pressure tilts it bright and adds resonance. *Macros: Open · Chaos · Ruin · Floor · Siren · Static · Void · Blitz.*
- **Collapse**: An engine-noise table squashed by a deep multiband, crushed, then the tape stops on release. Velocity squashes harder; the wheel crushes and tilts it bright; pressure drops bits and lifts the quiet parts. *Macros: Open · Chaos · Ruin · Floor · Squash · Static · Void · Implode.*

## Cinematic

| Preset | Character | Velocity → | Mod wheel → | Aftertouch → | LUFS | TP | Stress TP | Vel / MW / AT dB |
|---|---|---|---|---|---|---|---|---|
| **Leviathan Braam** | Huge, Aggressive, Heavy | Ladder A Cutoff +30%, Tube Drive +25% | Ladder A Cutoff +35%, Formant Mix +40% | Tube Drive +40%, Ladder A Res +30% | −17.3 | −5.9 | −5.5 | 6.2 / 2.5 / 3.8 |
| **Titan Horn** | Huge, Heavy, Warm | Ladder Env Amt +30%, Tube Drive +20% | Ladder A Cutoff +35%, Vowel −30% | Ladder A Res +35%, Tube Drive +30% | −18.8 | −6.1 | −5.5 | 3.2 / 2.5 / 3.5 |
| **Colossus Hit** (resonator: Membrane) | Huge, Aggressive, Heavy | Res Strike +30%, Ladder A Cutoff +30% | Hole Mix +35%, Res Decay +30% | Ladder Drive +40%, Tube Drive +30% | −20.3 | −4.1 | −4.3 | 1.8 / 11.6 / 2.0 |
| **Iron Siege** | Aggressive, Dirty, Huge, Metallic | Ladder A Cutoff +30%, Crush Mix +30% | Space Mix +40%, Tape Saturation +40% | Bit Depth −60%, Ladder A Res +40% | −16.0 | −4.5 | −4.7 | 1.7 / 4.0 / 1.8 |
| **Warship Bloom** | Huge, Evolving, Heavy | Ladder A Cutoff +20%, Ladder Env Amt +30% | Ladder A Cutoff +30%, Hole Size +25% | Tube Drive +35%, Formant Mix +35% | −18.3 | −5.3 | −5.4 | 3.0 / 0.2 / 2.0 |
| **Impact Ruin** (resonator: Bar) | Aggressive, Noisy, Huge, Metallic | Res Strike +35%, Ladder A Cutoff +30% | Crush Mix +40%, Hole Decay +30% | Res Stiffness +40%, Tube Drive +30% | −19.2 | −2.7 | −1.0 | 2.7 / 6.3 / 3.4 |
| **Buried Giant** (resonator: Membrane) | Heavy, Dark, Evolving | Sub Weight +30%, Ladder A Cutoff +20% | Tube Drive +45%, Grain Mix +40% | Res Input +40%, Ladder A Res +50% | −16.0 | −4.8 | −2.3 | 3.0 / 6.1 / 1.4 |
| **Abyssal Drop** | Heavy, Dark, Huge | Tube Drive +30%, Ladder A Cutoff +25% | LFO 1 Rate −25%, Hole Mix +30% | Tube Drive +35%, Ladder Drive +40% | −18.0 | −4.3 | −4.9 | 7.6 / 6.1 / 6.6 |
| **Tectonic Pulse** | Pulsing, Heavy, Dark | Ladder A Cutoff +25%, Tube Drive +20% | Ladder A Cutoff +30%, Tube Drive +30% | Ladder A Res +35%, Drone Tone +40% | −17.8 | −7.8 | −6.2 | 2.6 / 4.1 / 7.7 |
| **Gravity Well** | Huge, Dark, Evolving, Wide | Ladder A Cutoff +20%, Drone Tone +20% | Grain Mix +40%, Ladder A Cutoff +20% | Ladder A Res +35%, Drone Motion +40% | −21.2 | −8.4 | −7.6 | 2.9 / 2.3 / 1.0 |
| **Desert Throat** | Vocal, Haunted, Heavy | Formant Res +25%, Ladder A Res +15% | Vowel +40%, Ladder A Cutoff +30% | Ladder A Res +25%, Tube Drive +35% | −19.9 | −8.7 | −4.6 | 1.7 / 6.0 / 5.3 |
| **Prophecy Voice** | Vocal, Haunted, Airy | Vowel +25%, Ladder A Cutoff +20% | Formant Shift +30%, Grain Mix +40% | Tube Drive +45%, Tape Hiss +20% | −18.4 | −8.6 | −1.0 | 5.7 / 6.1 / 7.2 |
| **War Taiko** (resonator: Membrane) | Heavy, Aggressive, Huge | Res Strike +35%, Res Brightness +30% | Hole Mix +35%, Res Decay +35% | Tube Drive +40%, Res Stiffness +40% | −17.5 | −2.6 | −1.4 | 3.9 / 17.0 / 6.2 |
| **Choir of Ash** | Vocal, Dark, Huge, Haunted | Ladder A Cutoff +45%, Post Tilt +35% | Vowel −35%, Grain Mix +35% | Formant Shift +30%, Ladder A Res +30% | −20.7 | −8.1 | −7.2 | 3.0 / 3.9 / 3.1 |
| **Monolith Chant** | Vocal, Heavy, Dark | Formant Res +25%, Ladder A Cutoff +20% | Vowel −40%, Tube Drive +30% | Formant Shift +30%, Space Mix +40% | −19.3 | −9.6 | −9.5 | 2.3 / 2.6 / 3.7 |
| **Dust Horizon** | Warm, Huge, Evolving, Wide | Ladder A Cutoff +35%, Post Tilt +32% | Ladder A Cutoff +30%, Grain Mix +35% | WT PWM Depth +40%, Tape Hiss +40% | −21.0 | −7.9 | −7.2 | 5.2 / 3.0 / 3.7 |
| **Cathedral Organ** | Huge, Bright, Wide, Static | Grain Mix +30%, Ladder A Cutoff +15% | Ladder A Cutoff +35%, Grain Mix +40% | WT Pulse Width +30%, WT Morph +15% | −20.7 | −9.4 | −8.4 | 1.4 / 2.8 / 1.9 |
| **Singularity** | Huge, Evolving, Haunted, Wide | Ladder A Cutoff +20%, Grain Spray +30% | Grain Mix +35%, Ladder A Res +30% | Ladder A Cutoff +35%, Grain Pitch −25% | −21.2 | −7.9 | −7.6 | 4.5 / 2.1 / 3.1 |
| **Frozen Planet** (resonator: Bell) | Cold, Bright, Metallic, Wide | Res Strike +30%, Ladder A Cutoff +20% | Res Mix +35%, Exciter Amount +40% | Res Stiffness +45%, Ladder A Cutoff +35% | −17.4 | −1.7 | −1.0 | 3.9 / 6.3 / 1.0 |
| **Monument** | Huge, Bright, Wide, Detuned | Ladder A Cutoff +20%, Grain Mix +20% | Ladder A Cutoff +30%, MB Depth +40% | Ladder A Res +35%, WT PWM Depth +50% | −19.9 | −7.5 | −7.8 | 2.3 / 1.9 / 2.0 |
| **Endless Ascent** | Evolving, Huge, Bright | Ladder A Cutoff +25%, Ladder A Res +20% | Ladder A Cutoff +40%, Tube Drive +35% | Ladder A Res +40%, Hole Mix +35% | −19.8 | −8.9 | −2.5 | 3.4 / 1.5 / 2.0 |
| **Razor Wire** (resonator: String) | Metallic, Aggressive, Noisy | Res Brightness +20%, Tape Hiss +30% | Res Stiffness +30%, Tube Drive +40% | Res Tune +4%, Res Position +30% | −28.5 | −12.7 | −5.9 | 2.2 / 2.4 / 4.2 |
| **Battle Ostinato** | Aggressive, Pulsing, Dirty | Ladder A Cutoff +25%, Tube Drive +20% | Ladder A Cutoff +30%, MB Depth +40% | Ladder A Res +35%, Tube Drive +30% | −16.9 | −4.1 | −4.4 | 1.8 / 2.1 / 3.3 |
| **Storm Riser** | Noisy, Evolving, Huge | Ladder A Cutoff +30%, Tape Hiss +30% | LFO 1 Rate +30%, Hole Mix +30% | Tube Drive +40%, Grain Pitch +30% | −16.7 | −5.5 | −1.0 | 1.3 / 6.3 / 2.4 |
| **Black Sun** | Aggressive, Dark, Dirty, Huge | Ladder A Cutoff +20%, Tape Saturation +25% | Ladder A Cutoff +35%, Crush Mix +40% | Ladder A Res +40%, Bit Depth −35% | −20.1 | −6.4 | −5.4 | 7.6 / 5.8 / 3.5 |
| **Tension Engine** | Huge, Evolving, Dark | FM Env +40%, Ladder Env Amt +25% | FM Index +45%, Ladder A Cutoff +25% | FM Feedback +50%, Tube Drive +30% | −21.0 | −6.3 | −1.4 | 3.5 / 6.0 / 1.8 |
| **Thunder Sheet** (resonator: Plate) | Huge, Metallic, Dark | Res Strike +35%, Res Brightness +30% | Res Position +45%, Res Brightness +20% | Tube Drive +45%, Res Decay +30% | −18.0 | −2.3 | −1.5 | 7.7 / 4.6 / 13.4 |
| **Tam Bloom** (resonator: Gong) | Huge, Metallic, Haunted | Res Strike +30%, Res Brightness +25% | Res Decay +35%, Res Brightness −20% | Tube Drive +45%, Post Tilt +25% | −16.4 | −3.7 | −1.5 | 9.1 / 10.7 / 9.3 |

- **Leviathan Braam**: The trailer braam: a big-brass table with a pentode rasp, brass formants and a ladder that tears open over half a second, into a nine-second hall. Velocity hits brighter and harder; the wheel is the dynamics, opening the filter and pushing the brass; pressure growls. *Macros: Fury · Unrest · Snarl · Mass · Brass · Ash · Arena · Leviathan.*
- **Titan Horn**: Low brass for long lines and swells: a French-horn table through an open O vowel and a triode, with a horn vibrato that arrives after a second. Velocity sets how hard the attack speaks; the wheel is the dynamics, from a dark murmur to an open blare; pressure adds rasp and resonance. *Macros: Fury · Unrest · Snarl · Mass · Vowel · Ash · Arena · Titan.*
- **Colossus Hit**: A trailer impact: a big-brass blast and a struck drum skin that both fall an octave as they ring, into a concrete-dark hall. Velocity hits the skin harder and brighter; the wheel throws it further into the space and lengthens the boom; pressure drives the ladders. *Macros: Fury · Unrest · Snarl · Mass · Skin · Ash · Arena · Colossus.*
- **Iron Siege**: A war machine of a braam: a fuzzed bell-metal table through a starved tube, tape saturation and a touch of bit loss, with a gnashing resonance, ringing inside a steel tank and a dark hall. Velocity opens it and crushes harder; the wheel pushes it into the steel tank and saturates the tape; pressure drops the bits and bites the resonance. *Macros: Fury · Unrest · Snarl · Mass · Metal · Ash · Arena · Siege.*
- **Warship Bloom**: A braam that takes its time: an engine-growl table surfaces over a second and the ladders keep opening for three more, a fleet coming over the horizon in a twelve-second hall. Velocity starts it brighter; the wheel is the dynamics and widens the room; pressure drives the tube and the brass vowel. *Macros: Fury · Unrest · Snarl · Mass · Engine · Ash · Arena · Armada.*
- **Impact Ruin**: Destruction in one key: a struck steel bar and a crushed bell-metal blast that drop an octave together, into a concrete pipe and a long hall. Velocity hits the bar harder and brighter; the wheel crushes it and stretches the tail; pressure bends the bar's partials and drives the tube. *Macros: Fury · Unrest · Snarl · Mass · Steel · Ash · Arena · Ruin.*
- **Buried Giant**: Something enormous breathing under the sand: an octave-down didgeridoo table, a drum skin rumbling on the input, a drone a fifth wide and grains read backwards, all wandering slowly. Velocity adds weight and opens the ladder; the wheel growls the tube and thickens the grains; pressure rattles the skin harder. *Macros: Fury · Unrest · Snarl · Mass · Rumble · Ash · Arena · Awakening.*
- **Abyssal Drop**: The sub drop: a sine-to-triangle tone with triode harmonics falls a full octave over two and a half seconds, darkening as it goes, so it reads on small speakers and shakes big ones. Velocity drives it harder and brighter; the wheel slows the fall and opens the room; pressure saturates. *Macros: Fury · Unrest · Snarl · Mass · Fall · Ash · Arena · Abyss.*
- **Tectonic Pulse**: The heartbeat under a ticking-clock cue: a low animal-growl table that pumps on the eighths over a drone that never lets go. Velocity opens and drives it; the wheel is the intensity, brighter and dirtier; pressure tightens the resonance and brightens the drone. *Macros: Fury · Unrest · Snarl · Mass · Pump · Ash · Arena · Fault Line.*
- **Gravity Well**: A drone with no floor: a swarming voice table and a wide six-partial drone sinking into a thirty-second hole, with reversed grains an octave up glittering at the edge. Velocity opens it; the wheel brings up the grains; pressure raises the resonance and the drone's motion. *Macros: Fury · Unrest · Snarl · Mass · Glitter · Ash · Arena · Horizon.*
- **Desert Throat**: Overtone throat singing: the vox table through a tight resonant ladder and an O vowel, the whistle sweeping slowly across the harmonics over a low drone. Velocity sharpens the formants; the wheel moves the vowel and the whistle; pressure tightens the resonance and drives the tube. *Macros: Fury · Unrest · Snarl · Mass · Whistle · Ash · Arena · Sandstorm.*
- **Prophecy Voice**: A lone wailing voice for the desert: the vox table sung legato with a slow glide, a vibrato that blooms after a second, breath, an octave of grains above and a hall with a long pre-delay. Velocity brightens the vowel; the wheel strains the voice brighter and lifts the grains; pressure strains the voice and adds breath. *Macros: Fury · Unrest · Snarl · Mass · Strain · Ash · Arena · Prophecy.*
- **War Taiko**: Giant tuned drums: a drum skin struck hard over a sine thump that drops seven semitones in a sixth of a second, in a room big enough for an army. Velocity hits harder and brighter; the wheel pushes the drums back into the hall and lets them ring; pressure drives the tube and stiffens the skin. *Macros: Fury · Unrest · Snarl · Mass · Skin · Ash · Arena · Warband.*
- **Choir of Ash**: A dark choir the size of a canyon: the vox table singing an O that drifts toward U, an octave of grains above it and a drone below, in a fourteen-second hall. Velocity brightens the entry; the wheel is the crescendo, opening the vowel and filling in the grains; pressure lifts the formants and the resonance. *Macros: Fury · Unrest · Snarl · Mass · Vowel · Ash · Arena · Canyon.*
- **Monolith Chant**: Monks an octave down in a stone hall: the vox table through a dark O vowel and a cello body, a slow wide vibrato, a stairwell's early reflections and a long tail. Velocity sharpens the formants; the wheel opens the vowel and drives the voices; pressure lifts the formants and brings the stone closer. *Macros: Fury · Unrest · Snarl · Mass · Vowel · Ash · Arena · Monolith.*
- **Dust Horizon**: Sunrise over an endless desert: a drifting tambura table with slow pulse-width motion, a wide drone, sand-coloured air and grains an octave up, breathing in a twelve-second hall. Velocity opens it; the wheel is the swell, brighter and glittering; pressure deepens the motion and the air. *Macros: Fury · Unrest · Snarl · Mass · Tambura · Ash · Arena · Sunrise.*
- **Cathedral Organ**: A pipe organ in a cathedral at the edge of space: an organ-pipe table, a sixteen-foot sub, a clean four-foot rank of grains and a ten-second nave, set back in the room. Velocity adds the upper rank; the wheel is the swell box; pressure changes the stop toward a reedier pulse. *Macros: Fury · Unrest · Snarl · Mass · Stops · Ash · Arena · Full Organ.*
- **Singularity**: Falling into a black hole: a drifting spectral table and a six-partial drone smeared by slow reversed grains into a forty-five-second hole, everything wandering at the edge of hearing. Velocity opens it and scatters the grains; the wheel thickens the cloud and its resonance; pressure opens the ladder and drops the cloud an octave. *Macros: Fury · Unrest · Snarl · Mass · Spectra · Ash · Arena · Spaghettify.*
- **Frozen Planet**: Ice to the horizon: a slow-pulsing ring-tone table sets a bell ringing an octave up in sympathy, grains glitter above and an exciter lights the top of a fourteen-second hall. Velocity strikes the bells harder; the wheel brings the bells and the glitter forward; pressure stretches the bells and opens the ice. *Macros: Fury · Unrest · Snarl · Mass · Bells · Ash · Arena · Glacier.*
- **Monument**: The anthem pad: drifting, pulse-warped power-fifth saws doubled by a cloud of unison grains and a touch of tape wow, a bright wide drone underneath and a big hall, as wide as the engine goes. Velocity opens it; the wheel is the intensity, brighter and denser; pressure adds resonance and deepens the pulse warp. *Macros: Fury · Unrest · Snarl · Mass · Fifths · Ash · Arena · Anthem.*
- **Endless Ascent**: A Shepard-tone riser that never arrives: the saw climbs an octave every two bars while a grain copy an octave below takes over, so the reset is never heard. Velocity opens and sharpens it; the wheel is the intensity, brighter and driven; pressure sharpens the resonance and pushes it back into the hall. *Macros: Fury · Unrest · Snarl · Mass · Climb · Ash · Arena · Ascension.*
- **Razor Wire**: Tension on a bowed wire: a stiff, bright string excited by grit and bow noise, its pitch wavering and its bow point scratching, through a starved tube into a steel tank. Velocity bows harder and brighter; the wheel stiffens the wire and drives it; pressure bends it sharp and moves the bow. *Macros: Fury · Unrest · Snarl · Mass · Bow · Ash · Arena · Tension.*
- **Battle Ostinato**: Driving sixteenths for the chase: a solo-cello table gated on the sixteenths, sub and all, through a pentode and a multiband squeeze. Velocity digs in harder; the wheel is the intensity, brighter and denser; pressure bites the resonance and drives the tube. *Macros: Fury · Unrest · Snarl · Mass · Gate · Ash · Arena · Chase.*
- **Storm Riser**: Six seconds of gathering storm: a saw, wind noise and a grain cloud swell together while the ladder, the noise and the pitch all climb, into a ten-second hall. Velocity starts it brighter and windier; the wheel rushes the rise and widens the room; pressure drives the tube and lifts the grains. *Macros: Fury · Unrest · Snarl · Mass · Wind · Ash · Arena · Tempest.*
- **Black Sun**: The villain's theme: a dark-matter growl table through a starved tube, tape saturation and bit loss, a resonant ladder that snarls at random, and a dark eleven-second hall. Velocity opens it and saturates harder; the wheel tears the ladder open and crushes it; pressure snarls the resonance and drops the bits. *Macros: Fury · Unrest · Snarl · Mass · Grit · Ash · Arena · Eclipse.*
- **Tension Engine**: An underscore engine for suspense: a groaning spectral table bent by an operator at one and a half times its pitch (a sub-octave fifth appears underneath), the index and the table position drifting on their own, into a long dark hall. Velocity sets the bite; the wheel is the intensity, raising the index; pressure feeds the operator back on itself. *Macros: Fury · Unrest · Snarl · Mass · Index · Ash · Arena · Dread.*
- **Thunder Sheet**: A sheet of steel hung in a hall and hit with a padded beater: the plate model's twelve modes, including the near-twin pair that makes sheet metal shimmer, over a deep sine boom. The strike point drifts across the sheet so every hit rings differently. Velocity hits harder and brighter; the wheel moves the beater toward the edge; pressure drives the tube and lets it ring. *Macros: Fury · Unrest · Snarl · Mass · Beater · Ash · Arena · Thunder.*
- **Tam Bloom**: A tam-tam in a cathedral: dense shell modes that, when hit hard, bloom upward a beat after the strike as the energy spreads into the high modes, then settle and fall slightly in pitch. Soft hits stay pure and dark. Velocity is the whole instrument (play hard for the bloom); the wheel lets it ring longer and darker; pressure drives the tube. *Macros: Fury · Unrest · Snarl · Mass · Bloom · Ash · Arena · Gong Bath.*


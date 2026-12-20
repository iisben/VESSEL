# VESSEL

[![Latest Release](https://img.shields.io/github/v/release/iisben/VESSEL?color=8b5cf6&label=Latest%20Release)](https://github.com/iisben/VESSEL/releases/latest)

[**Download published builds for macOS, Windows and Linux**](https://github.com/iisben/VESSEL/releases/latest) · [All releases](https://github.com/iisben/VESSEL/releases)

VESSEL is a dark, spacious polyphonic hybrid synth for cinematic scoring, witch house and IDM. See the [sound direction and artist comparisons](docs/sound-direction.md). The sound starts in a sub oscillator pair, a wavetable oscillator, FM, a drone, noise and a granular looper, then runs through five sections: **Source → Ruin → Shape → Space → Pressure**. The last one keeps the low end mono and the output under a true-peak ceiling. It runs as a VST3, an AU (macOS) or a standalone app.

![VESSEL, Source section](docs/images/stage0.png)

## VESSEL 2.1.4

The resonator now supports all 16 voices. A key played again during a handoff leaves the outgoing sound fading smoothly. Dense aftertouch, bend and continuous controller messages feed the existing modulation clock directly. This saves work at small buffer sizes while keeping full oscillator, filter and oversampling quality. Note events still land at the requested sample.

This source tree includes a new [250-sound factory bank](PRESETS.md) with 90 cinematic, 82 witch house and 78 IDM patches. Type a name, instrument or playing technique in the browser to narrow the list. The arrows load sounds and Page Up and Page Down change categories.

- **VHS Age** treats the body and high frequencies separately at 4×. **Crush** softens the transitions between held samples with Post Flt. Turn both filters down for hard digital steps. **Z-Axis** is transparent at the centre. See the [Airwindows source review and measurements](docs/airwindows.md) and [credits for Chris Johnson’s ToTape8 and DeRez](Notices/Airwindows.txt).
- Hover over the preset name for a playing suggestion. **Detail** shows the same cue alongside the XY pad, MIDI response, texture, gate, feedback, dispersion and chorus. Select **Back** or any stage to return.
- **Peak Guard** in Detail → Shape eases loud attacks down before the clipper. It is enabled in the new factory sounds and uses the existing oversampling delay. Older saved sessions keep their gain settings. Enable Peak Guard there with Clipper on, or reload the updated patch to hear its new balance.
- The bowl, bell, plate, bar, membrane and gong models now introduce each strike over 1.5 ms. A repeated note leaves the ringing tail intact.
- Open the gear menu to copy your current sound to the other A/B slot and compare edits. A/B slots are temporary. Saving a project stores the active sound.
- Tube and magnetic saturation run at 8× below 88.2 kHz and 4× from 88.2 kHz up. Tape Age adds anti-aliased saturation. Black Hole and Haas crossfade changes in delay time.
- Turn up **Tone** in the Sub section to bring bass lines forward on small speakers. Weight controls saturation independently.
- Play overlapping notes in Legato mode for a glide that settles within the time on the panel. Per-key pressure follows the held note when the top note is released.
- High FM ratios ease back at the top of the keyboard. The granular and VHS heads use band-limited interpolation, and frozen grains fade through their loop points.
- The bank replaces the previous program list. Program 0 is still Init. Save the full instrument state in existing projects, since a MIDI program number alone now selects a different patch.

See the [audio checks and build notes](docs/2.1-audio.md) for measurements, known limits and instructions for rendering the three new arrangements.

![VESSEL Detail controls](docs/images/detail.png)

## Demos from the original bank

Five single-instance renders, 48 kHz, no outside effects or layering. They were recorded with the original preset bank, which is kept in `Presets/Archive/`.

> GitHub mutes embedded videos. Click the speaker icon in a player to hear it.

### 1. Cathedral Organ

https://github.com/user-attachments/assets/07af5b67-76d8-41ce-b92d-2d9a846cfede

### 2. Titan Horn

https://github.com/user-attachments/assets/f78396d7-5f12-4244-a275-57bb8f9d1e2b

### 3. War Taiko

https://github.com/user-attachments/assets/3435c216-ee33-42ca-9bee-d8499a7918c6

### 4. Choir of Ash

https://github.com/user-attachments/assets/020aba28-49af-4a02-9fdf-6d9cb702a902

### 5. Monument

https://github.com/user-attachments/assets/5147929c-6baf-45ee-9b01-439ebcf830f9

---

## Sections

| II · Ruin (Tilt, Tube, Bias, Crush, VHS, Motor) | III · Shape (Ladders, Follower, Unmask, Vox, Resonator) |
|---|---|
| ![II · Ruin](docs/images/stage1.png) | ![III · Shape](docs/images/stage2_gong.png) |

| IV · Space (Depth, Body, Black Hole, Haas) | V · Pressure (Multiband, Ducker) |
|---|---|
| ![IV · Space](docs/images/stage3.png) | ![V · Pressure](docs/images/stage4.png) |

| Modulation (LFOs and expression) | Preset browser |
|---|---|
| ![LFOs](docs/images/lfo.png) | ![Preset browser](docs/images/browser.png) |

---

## What's in it

- **I · Source:** two phase-locked sub oscillators, a wavetable oscillator with 379 CC0 tables (Echo Sound Works Core Tables), through-zero FM, a six-partial drone, dust and vinyl noise, and a granular looper that can freeze and stutter.
- **II · Ruin:** tilt EQ, tube saturation (triode, pentode, starved) with supply sag, a bit and sample-rate crusher, VHS wow, flutter and dropouts, and a tape-stop motor you can play.
- **III · Shape:** two self-oscillating ladder filters, an envelope-follower filter, Unmask (a filter that clears space for the sub), a vowel filter, and a resonator with eight models: string, tube, bell, bar, drum, plate, bowl and gong.
- **IV · Space:** a front-to-back depth delay, convolution with built-in rooms or your own impulse responses, the Black Hole reverb (up to infinite hold), and Haas widening that leaves the bass mono.
- **V · Pressure and output:** three-band upward and downward compression, a ducker keyed from the sub, mono below a crossover, an exciter, a soft clipper and a true-peak ceiling.
- **Modulation:** eight named macros per preset, three LFOs (drawable, warpable), drag-and-drop routing, velocity, mod wheel, channel and polyphonic aftertouch, MPE, and MIDI Learn.
- **Presets:** 250 factory sounds in 15 categories, plus Init. See [PRESETS.md](PRESETS.md).

---

## Installing

Choose the archive for your system from the [releases page](https://github.com/iisben/VESSEL/releases). The filenames below use 2.1.4 as an example. Check the version in the archive you downloaded.

### macOS (Apple Silicon and Intel)

Unzip `VESSEL-2.1.4-macOS-Universal.zip` (or the separate VST3 or AU zip) and copy:

- `VESSEL.vst3` to `~/Library/Audio/Plug-Ins/VST3/`
- `VESSEL.component` to `~/Library/Audio/Plug-Ins/Components/`
- `VESSEL.app` to `/Applications/` or `~/Applications/` if you want the standalone app

The builds are ad-hoc signed. If Gatekeeper blocks them the first time, run:

```bash
xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/VESSEL.vst3 ~/Library/Audio/Plug-Ins/Components/VESSEL.component
```

### Windows (64-bit)

Unzip `VESSEL-2.1.4-Windows-x64.zip` and copy the whole `VESSEL.vst3` folder to:

```text
C:\Program Files\Common Files\VST3\
```

Keep the folder as it is, because the wavetables are inside it. The standalone app is `Standalone\VESSEL.exe`. If SmartScreen stops it, choose **More info**, then **Run anyway**.

### Linux (x86_64)

Extract the archive and copy the whole `VESSEL.vst3` folder to `~/.vst3/`:

```bash
tar -xzf VESSEL-2.1.4-Linux-x86_64.tar.gz
mkdir -p ~/.vst3
cp -r VESSEL-2.1.4-Linux-x86_64/VESSEL.vst3 ~/.vst3/
```

Then rescan plug-ins in your DAW. The standalone app is `Standalone/VESSEL`.

To build it yourself on Ubuntu or Debian:

```bash
./scripts/build_linux.sh --install
```

---

## Changes in v2.0.5

- Calmer Dust noise (fewer crackle spikes and less hiss), and a resonant low-pass on the master output (`Out Cut` and `Out Res`), which LFOs, macros and the XY pad can also move.
- The standalone app finds MIDI keyboards on its own, starts with audio input off, and can be played from the computer keyboard (the `KEYS` button in the header).
- Checked with pluginval (strictness 10, VST3 and AU), `auval -strict`, the Steinberg VST3 validator, and the ASan, UBSan, TSan and RTSan sanitizers.
- Resonator models now ring at full strength on the first note after switching presets, and DC offset is filtered after the crusher and the output clipper.
- A rebuilt analogue core: ladder and diode filters, tape hysteresis and transformer saturation, a vactrol low-pass gate, supply sag, phase dispersion, and a bucket-brigade chorus.
- Better-sounding wavetables (more mip levels, Hermite interpolation), anti-aliased saturation, oversampling with latency reported to the host, and smoother modulation.
- MPE and polyphonic aftertouch, MIDI Learn, A/B compare, and undo and redo.
- A larger default window (1388 × 873), clearer type, and an OpenGL background that reacts to what you play.
- Native Linux builds alongside macOS and Windows.

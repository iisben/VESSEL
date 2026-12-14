# VESSEL

[![Latest Release](https://img.shields.io/github/v/release/iisben/VESSEL?color=8b5cf6&label=Latest%20Release)](https://github.com/iisben/VESSEL/releases/latest)

[**Download the latest release (v2.0.5): macOS Universal, Windows x64, Linux x86_64**](https://github.com/iisben/VESSEL/releases/latest) · [All releases](https://github.com/iisben/VESSEL/releases)

VESSEL is a dark polyphonic synth with its effects built in, aimed at film and trailer music, IDM, witch house and heavy bass. The sound starts in a sub oscillator pair, a wavetable oscillator, FM, a drone, noise and a granular looper, then runs through five sections: **Source → Ruin → Shape → Space → Pressure**. The last one keeps the low end mono and the output under a true-peak ceiling. It runs as a VST3, an AU (macOS) or a standalone app.

![VESSEL, Source section](docs/images/stage0_fm.png)

## Demos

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
- **Modulation:** eight named macros per preset, three LFOs (drawable, warpable), drag-and-drop routing, velocity, mod wheel, channel and polyphonic aftertouch, MPE, and MIDI Learn. Lights Out mode darkens the panel and turns the mouse into a torch.
- **Presets:** 100 factory presets, 50 cinematic and 50 witch house and darkwave, all levelled to about −16 LUFS. See [PRESETS.md](PRESETS.md).

---

## Installing

Get the zip for your system from the [latest release](https://github.com/iisben/VESSEL/releases/latest).

### macOS (Apple Silicon and Intel)

Unzip `VESSEL-2.0.5-macOS-Universal.zip` (or the separate VST3 or AU zip) and copy:

- `VESSEL.vst3` to `~/Library/Audio/Plug-Ins/VST3/`
- `VESSEL.component` to `~/Library/Audio/Plug-Ins/Components/`
- `VESSEL.app` to `/Applications/` or `~/Applications/` if you want the standalone app

The builds are ad-hoc signed. If Gatekeeper blocks them the first time, run:

```bash
xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/VESSEL.vst3 ~/Library/Audio/Plug-Ins/Components/VESSEL.component
```

### Windows (64-bit)

Unzip `VESSEL-2.0.5-Windows-x64.zip` and copy the whole `VESSEL.vst3` folder to:

```text
C:\Program Files\Common Files\VST3\
```

Keep the folder as it is, because the wavetables are inside it. The standalone app is `Standalone\VESSEL.exe`. If SmartScreen stops it, choose **More info**, then **Run anyway**.

### Linux (x86_64)

Extract the archive and copy the whole `VESSEL.vst3` folder to `~/.vst3/`:

```bash
tar -xzf VESSEL-2.0.5-Linux-x86_64.tar.gz
mkdir -p ~/.vst3
cp -r VESSEL-2.0.5-Linux-x86_64/VESSEL.vst3 ~/.vst3/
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

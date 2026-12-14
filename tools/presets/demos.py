#!/usr/bin/env python3
"""Render listening demos of the factory bank: one clip per preset, a montage per style, and three layered cues.

    tools/presets/demos.py [out dir, default renders/demos] [--bench path/to/PresetBench]

Everything in them is VESSEL: no samples, no outside effects. Clips are left at the preset's own level.
The wheel rises through the second half of every sustained clip. Cues are summed and peak-normalised.
"""
import argparse, os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bench as B
import xml.etree.ElementTree as ET

BANK = os.path.join(B.ROOT, 'Presets', 'FactoryBank.xml')


def line(beat, *notes):
    """(beat, length in beats, note or chord, velocity) -> seconds."""
    out = []
    for at, ln, n, v in notes:
        for k in (n if isinstance(n, (list, tuple)) else [n]): out.append((at * beat, ln * beat * .98, k, v))
    return out


def ramp(t0, t1, cc, a, b, n=40): return [(t0 + (t1 - t0) * i / n, cc, a + (b - a) * i / n) for i in range(n + 1)]


# chords: D minor, B flat, F, C (cinematic) / A minor, F, D minor, E (dark)
DM, BB, FA, CM = [50, 57, 62, 65], [46, 53, 62, 65], [53, 57, 60, 65], [48, 55, 60, 64]
AM, FM, DD, EM = [45, 52, 57, 60], [41, 48, 57, 60], [50, 53, 57, 62], [40, 47, 56, 59]


def clip(style, role):
    """Phrase, controller moves, length and tempo for one preset's clip."""
    dark = style == 'Dark'
    bpm = 116 if dark else 84
    b = 60 / bpm
    if role in ('Pad', 'Vox', 'Drone'):
        a, c = (AM, FM) if dark else (DM, BB)
        if role == 'Drone': a, c = [k - 12 for k in a[:2]], [k - 12 for k in c[:2]]
        n = [(0, 3.4, k, .7) for k in a] + [(3.6, 3.4, k, .76) for k in c]
        return n, ramp(4.2, 6.6, 1, 0, .85), 9.6, bpm
    if role == 'Bass':
        r = 33 if dark else 38
        n = line(b, (0, .9, r, .85), (1, .45, r, .6), (1.5, .45, r + 12, .7), (2, .9, r, .8), (3, .45, r + 3, .7), (3.5, .45, r - 2, .75),
                 (4, .9, r - 4, .85), (5, .45, r - 4, .6), (5.5, .45, r + 8, .7), (6, .9, r - 2, .8), (7, .95, r - 2, .9), (8, 3, r, .9))
        return n, ramp(4 * b, 7.5 * b, 1, 0, .8) + ramp(9 * b, 11 * b, 128, 0, .7), 12.5 * b + 1.2, bpm
    if role == 'Lead':
        r = 69 if dark else 62
        n = line(b, (0, 1.5, r, .7), (1.5, .5, r + 3, .65), (2, 1.9, r + 7, .82), (4, .5, r + 5, .7), (4.5, .5, r + 3, .65), (5, 1, r + 2, .7), (6, 1.9, r - 2, .75), (8, 3.6, r, .8))
        return n, ramp(9 * b, 11 * b, 1, 0, .9) + ramp(2.4 * b, 3.6 * b, 128, 0, .6, 20) + [(3.9 * b, 128, 0)], 12 * b + 1.6, bpm
    if role == 'Keys':
        a, c = (AM, FM) if dark else (DM, BB)
        n = line(b, (0, 1.9, a, .62), (2, .9, a[-1] + 7, .72), (3, .9, a[-1] + 5, .58), (4, 1.9, c, .7), (6, .9, c[-1] + 7, .78), (7, .9, c[-1] + 3, .5),
                 (8, 3, a, .9), (9, .9, a[-1] + 12, .85))
        return n, ramp(8 * b, 11 * b, 1, 0, .8), 12 * b + 1.8, bpm
    if role == 'Pluck':
        seq = [57, 64, 69, 72, 71, 64, 76, 72] if dark else [62, 69, 74, 77, 76, 69, 81, 77]
        n = line(b, *[(i * .5, .4, seq[i % 8] + (0 if i < 16 else -4 if dark else -5), .5 + .35 * ((i * 5) % 8) / 8) for i in range(22)], (11, 1, seq[0] - 12, .95))
        return n, ramp(5 * b, 10 * b, 1, 0, .8), 12 * b + 1.5, bpm
    r = [26, 38, 45] if not dark else [33, 40, 45]
    return [(0, 3, k, .95) for k in r] + [(4, 3, k - 2, .75) for k in r], ramp(4, 6, 1, 0, .8), 8.5, bpm


def cue(name, bpm, beats, layers):
    b = 60 / bpm
    return name, bpm, beats * b + 4, [(p, g, line(b, *n), [(t * b, c, v) for t, c, v in m]) for p, g, n, m in layers]


def bars(chords, length, v=.7, gap=.0): return [(i * length, length - gap, c, v) for i, c in enumerate(chords)]


def cues():
    prog = [DM, BB, FA, CM, DM, BB, [43, 50, 58, 62], [45, 52, 61, 64]]
    roots = [26, 22, 29, 24, 26, 22, 31, 33]
    ost = lambda c: [c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 12]
    out = [cue('Cue 1 - cinematic', 78, 34, [
        ('Cathedral Dawn', -6, bars(prog, 4, .66) + [(32, 2, DM, .7)], ramp(12, 30, 1, 0, .7)),
        ('Felt Room', -5, [(i * 4 + k, 1.4, prog[i][(k * 3) % 4] + 12, .5 + .08 * k) for i in range(4) for k in range(4)], []),
        ('Tectonic Floor', -8, [(i * 4, 3.8, roots[i] + 12, .75) for i in range(2, 8)] + [(32, 2, 38, .9)], []),
        ('Kinetic Thread', -10, [(16 + i * .5, .4, ost(prog[4 + i // 8])[i % 4], .5 + .3 * (i % 4 == 0) + i / 160) for i in range(32)], ramp(16, 30, 1, 0, .8)),
        ('Lone Horn', -7, [(16, 3, 62, .6), (19, 1, 65, .6), (20, 3.5, 70, .75), (23.5, .5, 69, .6), (24, 2, 67, .75), (26, 2, 70, .8), (28, 3.8, 69, .9)], ramp(24, 30, 1, 0, .6)),
        ('Drum of Ages', -6, [(16 + i * 2, 1, 38 if i % 4 else 33, .6 + .05 * i) for i in range(8)] + [(32, 2, 26, 1)], []),
        ('Titan Braam', -7, [(32, 3, [38, 45, 50], .95)], []),
        ('Dust Cathedral', -10, [(0, 15.5, [50, 57], .6)], [])])]
    wh = [AM, FM, DD, EM]
    out.append(cue('Cue 2 - witch house', 66, 34, [
        ('Ash Veil', -6, bars(wh * 2, 4, .68) + [(32, 2, AM, .7)], ramp(8, 30, 1, 0, .7)),
        ('Opium Low', -6, [(i * 4 + d, l, [33, 29, 38, 28][i % 4] + o, v) for i in range(8) for d, l, o, v in ((0, 2.4, 0, .9), (2.75, .9, 0, .7), (3.5, .45, 12, .6))], []),
        ('Grave Bells', -8, [(i * 4 + d, 1, wh[i % 4][k] + 12, v) for i in range(8) for d, k, v in ((0, 3, .6), (1.5, 2, .5), (3, 1, .55))], []),
        ('Chopped Hymn', -8, bars([[c + 12 for c in x[1:]] for x in wh], 4, .7) and [(16 + i * 4, 3.8, [c + 12 for c in wh[i][1:]], .7) for i in range(4)], []),
        ('Hex Saw', -8, [(16, 3.5, 69, .7), (19.5, .5, 72, .6), (20, 3.5, 72, .75), (24, 1.5, 74, .75), (25.5, .5, 72, .6), (26, 2, 69, .7), (28, 4, 68, .8)], ramp(24, 31, 1, 0, .8)),
        ('Seance', -11, [(0, 15, 45, .6), (32, 2, 45, .6)], [])]))
    dw = [AM, AM, FM, FM, DD, DD, EM, EM]
    r8 = [33, 33, 29, 29, 38, 38, 28, 28]
    out.append(cue('Cue 3 - darkwave', 124, 68, [
        ('Cold Sequence', -6, [(i * .5, .42, r8[i // 8 % 8] + (12 if i % 8 in (3, 6) else 0), .62 + .25 * (i % 4 == 0)) for i in range(128)] + [(64, 2, 33, .9)], ramp(16, 60, 1, 0, .6)),
        ('Cold Machine', -8, [(16 + i * 4, 3.9, dw[i % 8], .65) for i in range(12)] + [(64, 3, AM, .7)], ramp(32, 60, 1, 0, .6)),
        ('Ice Arp', -11, [(32 + i * .5, .4, (dw[i // 8 % 8] * 2)[(i * 3) % 4] + 12, .5 + .3 * (i % 3 == 0)) for i in range(64)], ramp(32, 60, 1, 0, .7)),
        ('Sodium Grave', -8, [(32, 3, 76, .75), (35, 1, 74, .6), (36, 2, 72, .7), (38, 1.9, 71, .65), (40, 3, 72, .75), (43, 1, 69, .6), (44, 3.8, 65, .7),
                            (48, 3, 74, .75), (51, 1, 72, .6), (52, 2, 69, .7), (54, 1.9, 65, .65), (56, 3, 68, .8), (59, 1, 71, .7), (60, 4, 76, .9), (64, 3, 69, .8)], ramp(60, 63, 128, 0, .8)),
        ('Funeral Organ', -11, [(48 + i * 4, 3.9, [c + 12 for c in dw[(4 + i) % 8][1:]], .6) for i in range(4)] + [(64, 3, [57, 60, 64], .7)], [])]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out', nargs='?', default=os.path.join(B.ROOT, 'renders', 'demos'))
    ap.add_argument('--bench', default=os.environ.get('PRESET_BENCH', os.path.join(B.ROOT, 'build', 'PresetBench_artefacts', 'Release', 'PresetBench')))
    a = ap.parse_args()
    bank = [(p.get('name'), p.get('category')) for p in ET.parse(BANK).getroot().iter('VesselPreset') if p.get('category') != 'Init']
    b = B.Bench(BANK, a.bench)
    jobs = []
    for n, c in bank:
        style, role = c.split()
        notes, moves, secs, bpm = clip(style, role)
        jobs.append((n, c, secs, b.add(n, secs, notes, moves=moves, bpm=bpm)))
    layered = [(name, secs, [(p, g, b.add(p, secs, n, moves=m, bpm=bpm)) for p, g, n, m in ls]) for name, bpm, secs, ls in cues()]
    b.run()

    os.makedirs(os.path.join(a.out, 'presets'), exist_ok=True)
    for style, title in (('Cine', 'Cinematic'), ('Dark', 'Witch house and darkwave')):
        parts, text, t = [], [], 0.0
        for n, c, secs, j in jobs:
            if not c.startswith(style): continue
            x = b.get(j)
            f = int(.25 * B.SR)
            x[-f:] *= np.linspace(1, 0, f)[:, None]
            sf.write(os.path.join(a.out, 'presets', f'{c} - {n}.wav'), x, B.SR, 'PCM_24')
            text.append(f'{int(t // 60)}:{int(t % 60):02d}  {n}  ({c})')
            parts += [x, np.zeros((int(.15 * B.SR), 2))]
            t += len(x) / B.SR + .15
        sf.write(os.path.join(a.out, f'Montage - {title}.wav'), np.concatenate(parts), B.SR, 'PCM_24')
        open(os.path.join(a.out, f'Montage - {title}.txt'), 'w').write('\n'.join(text) + '\n')
    for name, secs, ls in layered:
        mix = sum(b.get(j) * 10 ** (g / 20) for _, g, j in ls)
        pk = np.abs(mix).max()
        f = int(2 * B.SR)
        mix[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
        sf.write(os.path.join(a.out, f'{name}.wav'), mix * 10 ** (-1 / 20) / pk, B.SR, 'PCM_24')
        print(f'{name}: {secs:.0f} s, peak before normalising {20 * np.log10(pk):.1f} dBFS, {B.lufs(mix / pk):.1f} LUFS at full scale;', ', '.join(p for p, _, _ in ls))
    print(len(jobs), 'clips ->', a.out)


if __name__ == '__main__':
    main()

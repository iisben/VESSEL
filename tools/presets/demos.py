#!/usr/bin/env python3
"""Render listening demos of the factory bank: one clip per preset, a montage per style, and three layered cues.

    tools/presets/demos.py [out dir, default renders/demos] [--bench path/to/PresetBench]

Everything in them is VESSEL: no samples, no outside effects. Clips are left at the preset's own level.
The wheel rises through the second half of every sustained clip. Cues are summed and peak-normalised.
"""
import argparse, json, os, shutil, sys
from pathlib import Path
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


def overlap(notes, joins):
    """Connect selected intervals while keeping the first attack and final release."""
    for i in joins:
        start, _, key, velocity = notes[i]
        notes[i] = (start, notes[i + 1][0] - start + .062, key, velocity)


def clip(style, role, legato=False):
    """Phrase, controller moves, length and tempo for one preset's clip."""
    dark = style == 'Witch'
    bpm = 76 if dark else 137 if style == "IDM" else 84
    b = 60 / bpm
    if role in ('Pad', 'Vox', 'Drone', 'Strings', 'Pulse'):
        a, c = (AM, FM) if dark else (DM, BB)
        if role == 'Drone': a, c = [k - 12 for k in a[:2]], [k - 12 for k in c[:2]]
        n = [(0, 3.4, k, .7) for k in a] + [(3.6, 3.4, k, .76) for k in c]
        return n, ramp(4.2, 6.6, 1, 0, .85), 9.6, bpm
    if role == 'Bass':
        r = 33 if dark else 38
        n = line(b, (0, .9, r, .85), (1, .45, r, .6), (1.5, .45, r + 12, .7), (2, .9, r, .8), (3, .45, r + 3, .7), (3.5, .45, r - 2, .75),
                 (4, .9, r - 4, .85), (5, .45, r - 4, .6), (5.5, .45, r + 8, .7), (6, .9, r - 2, .8), (7, .95, r - 2, .9), (8, 3, r, .9))
        if legato: overlap(n, (1, 4, 7, 10))
        return n, ramp(4 * b, 7.5 * b, 1, 0, .8) + ramp(9 * b, 11 * b, 128, 0, .7), 12.5 * b + 1.2, bpm
    if role == 'Lead':
        r = 69 if dark else 62
        n = line(b, (0, 1.5, r, .7), (1.5, .5, r + 3, .65), (2, 1.9, r + 7, .82), (4, .5, r + 5, .7), (4.5, .5, r + 3, .65), (5, 1, r + 2, .7), (6, 1.9, r - 2, .75), (8, 3.6, r, .8))
        if legato: overlap(n, (0, 1, 4, 5))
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
    out = [cue('01 - The Last Crossing', 82, 35, [
        ('Paper Moons', -8, bars(prog, 4, .61) + [(32, 3, DM, .65)], ramp(12, 30, 1, 0, .46)),
        ('Sunken Piano', -4, [(4*i+t, d, prog[i][k]+12, v) for i in range(4)
            for t, d, k, v in ((0,1.86,2,.73), (.8,1.2,1,.51), (2.5,1.23,3,.6))] + [(32,2.6,74,.5)], []),
        ('Low Country', -10, [(4*i, 3.88, roots[i]+12, .68) for i in range(2,8)] + [(32, 2, 38, .79)], []),
        ('Tremolo Map', -10, [(16+i*.5, .41, ost(prog[4+i//8])[i%4]-12, .46+.25*(i%4==0)+i/180)
            for i in range(31)], ramp(16, 30, 1, 0, .5)),
        ('The Crossing', -8, [(16, 3, 62, .6), (19, 1, 65, .6), (20, 3.5, 70, .75), (23.5, .5, 69, .6),
            (24, 2, 67, .75), (26, 2, 70, .8), (28, 3.4, 69, .87)], ramp(24, 30, 128, 0, .41)),
        ('Crater Drum', -6, [(16+i*2, .72, 38 if i%4 else 33, .55+.05*i) for i in range(8)] + [(32, 2, 38, 1)], []),
        ('Iron Choir', -9, [(8,2,[38,45],.62), (32, 3, [38,45,50], .88)], []),
        ('Water Table', -11, [(0, 15.5, [50,57], .6)], [])])]
    wh = [AM, FM, DD, EM]
    out.append(cue('02 - Lake Ritual', 76, 34, [
        ('Rain on Tape', -10, bars(wh*2, 4, .6) + [(32, 2, AM, .68)], ramp(8, 30, 1, 0, .5)),
        ('Club Shroud', -7, [(4*i+t,d,[33,29,38,28][i%4]+o,v) for i in range(1,8)
            for t,d,o,v in ((0,2.17,0,.78), (2.75,.93,0,.61), (3.5,.44,12,.53))] + [(32,1.7,33,.7)], []),
        ('Night School', -8, [(4*i+t, .78, wh[i%4][k]+12, v) for i in range(8)
            for t,k,v in ((0,3,.57), (1.5,2,.48), (3,1,.5))], []),
        ('Choir Cut', -10, [(16+4*i, 3.68, [k+12 for k in wh[i][1:]], .61) for i in range(4)], []),
        ('Pale Rider', -9, [(16,3.64,69,.68), (19.5,.5,72,.6), (20,3.5,72,.75), (24,1.61,74,.71),
            (25.5,.6,72,.56), (26,2,69,.7), (28,3.8,68,.75), (32,2,69,.55)], ramp(24,31,1,0,.55)),
        ('Candle Wax', -2, [(4*i+t,.45,35,v) for i in range(2,8)
            for t,v in ((0,.95),(1.75,.63),(3.25,.8))] + [(32,.7,39,.85)], []),
        ('Knife Switch', -12, [(4*i+2,.24,60,.72) for i in range(2,8)], [])]))
    # A five-note cell runs across the bar lines, interrupted by short gaps.
    cells = [62, 69, 77, 64, 72]
    cycle = [38,38,34,34,41,41,36,36,38,38,34,36]
    skips = {11,23,24,25,33,35,40,56,58,60,61,62,63,72,84,92,93,94,95}
    out.append(cue('03 - Broken Grid', 141, 50, [
        ('Bit Garden', -7, [(i*4,.94,prog[i%4][1:],.68) for i in range(12)]
            + [(4*i+2.76,1,prog[i%4][2]+12,.49) for i in range(11)] + [(48,1.6,DM,.63)], []),
        ('Pin Matrix', -12, [(i*.5+.04*(i%2),.19,cells[i%5]-(2 if i%32>=24 else 0),.39+.31*(i%3==0))
            for i in range(96) if i not in skips], ramp(28,40,1,0,.52)),
        ('Rubber Index', -5, [(4*i+t,d,cycle[i]+k,v) for i in range(2,12) if i!=7
            for t,d,k,v in ((0,.91,0,.86),(1.27,.23,12,.59),(1.75,1.14,0,.71),(3.5,.38,7,.62))], []),
        ('Mesh Drum', -1, [(4*i+t,.29,38,v) for i in range(2,12) if i!=7
            for t,v in ((0,.92),(.75,.49),(2.5,.83))] + [(48,.48,38,.93)], []),
        ('Reset Spring', -14, [(4*i+t,.12,60,.66) for i in range(2,12) for t in (1,3)]
            + [(31+i*.125,.1,55+i,.31+.05*i) for i in range(8)], []),
        ('Divided Air', -11, [(i*4,2.37,prog[i%4][1:],.56) for i in (4,5,6,8,9,10,11)], ramp(32,46,1,0,.45)),
        ('Glass Ant', -10, [(28,.8,77,.79),(29,.46,76,.63),(30,1,72,.66),(47,.5,69,.61),(48,1.4,74,.73)], [])]))
    return out


def listening_page(dest):
    """An offline index of the arrangements and single-patch WAVs."""
    data = []
    styles = {'Cine': 'Cinematic', 'Witch': 'Witch house', 'IDM': 'IDM'}
    for style, (name, _, _, layers) in zip(styles.values(), cues()):
        data.append(dict(title=name.split(' - ', 1)[-1], style='Cue', role='',
                         label='Arrangement  /  '+style, file=name+'.wav',
                         note=', '.join(layer[0] for layer in layers)+'.'))
    for p in ET.parse(BANK).getroot():
        category, name = p.get('category'), p.get('name')
        if category == 'Init':
            continue
        style, role = category.split()
        data.append(dict(title=name, style=style, role=role, label=styles[style]+'  /  '+role,
                         note=p.get('description'), file=f'presets/{category} - {name}.wav', tags=p.get('tags')))
    for item in data:
        if not (dest/item['file']).is_file():
            raise FileNotFoundError(item['file'])
        item['text'] = ' '.join(item.values()).lower()
    page = Path(__file__).with_name('auditions.html').read_text(encoding='utf-8')
    encoded = json.dumps(data, ensure_ascii=False).replace('<', r'\u003c')
    (dest/'index.html').write_text(page.replace('__DATA__', encoded), encoding='utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out', nargs='?', default=os.path.join(B.ROOT, 'renders', 'demos'))
    ap.add_argument('--bench', default=os.environ.get('PRESET_BENCH', os.path.join(B.ROOT, 'build', 'PresetBench_artefacts', 'Release', 'PresetBench')))
    ap.add_argument('--jobs', type=int, default=8)
    ap.add_argument('--cues-only', action='store_true')
    a = ap.parse_args()
    bank = [p for p in ET.parse(BANK).getroot().iter('VesselPreset') if p.get('category') != 'Init']
    b = B.Bench(BANK, a.bench, a.jobs)
    jobs = []
    for preset in ([] if a.cues_only else bank):
        n, c = preset.get('name'), preset.get('category')
        legato = preset.find("P[@id='voice_mode'][@v='Legato']") is not None
        style, role = c.split()
        notes, moves, secs, bpm = clip(style, role, legato)
        jobs.append((n, c, secs, b.add(n, secs, notes, moves=moves, bpm=bpm)))
    layered = [(name, secs, [(p, g, b.add(p, secs, n, moves=m, bpm=bpm)) for p, g, n, m in ls]) for name, bpm, secs, ls in cues()]
    b.run()

    os.makedirs(a.out if a.cues_only else os.path.join(a.out, 'presets'), exist_ok=True)
    for style, title in (('Cine', 'Cinematic'), ('Witch', 'Witch house'), ('IDM', 'IDM')):
        if not jobs: break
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
    if not a.cues_only:
        listening_page(Path(a.out))
    shutil.rmtree(b.tmp)
    print(len(jobs), 'clips ->', a.out)


if __name__ == '__main__':
    main()

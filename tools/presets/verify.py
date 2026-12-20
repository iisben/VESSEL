"""Factory acceptance renders. Run with audio-python and PRESET_BENCH set.

Each patch receives its own register phrase, the same reference performance
for every pair comparison, and individual and combined controller tests.
Files can be cached to iterate on a small part of the score.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import itertools
import json
import os
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

import numpy as np
from scipy.signal import resample_poly
import soundfile as sf
import bench as b


def plan(engine, name, role):
    phrase = b.SPEC[role]['phrase']
    base = [(t, d, k, .75) for t, d, k in phrase]
    # Same pitches, tempo and velocities, even across different categories.
    common = [(0, 1.55, 45, .8), (1.75, .74, 60, .86)]
    notes = [(0, 1.38, k, .77) for k in b.SPEC[role]['chord']]
    jobs = dict(phrase=engine.add(name, 8, base), common=engine.add(name, 3.4, common))
    for label, vel, wheel, press in [('ref',.77,0,0), ('vel',.34,0,0), ('mw',.77,1,0), ('at',.77,0,1)]:
        jobs[label] = engine.add(name, 2.05, [(t,d,k,vel) for t,d,k,_ in notes], mw=wheel, at=press)
    for i in range(1, 9):
        jobs[str(i)] = engine.add(name, 2.05, notes, sets={f'macro{i}': 1})
    jobs['stress'] = engine.add(name, 3.2, [(0, 2.4, k, 1) for k in b.SPEC[role]['chord']],
                                mw=1, at=1, sets={f'macro{i}': 1 for i in range(1,9)})
    return jobs


def true_peak(x):
    return b.peak_db(resample_poly(x, 4, 1, axis=0, window=('kaiser', 9)))


def measure(task):
    name, key, jobs, dest = task
    audio = {k: np.fromfile(v, np.float32).reshape(-1, 2).astype(float) for k,v in jobs.items()}
    if not all(np.isfinite(v).all() for v in audio.values()):
        raise ValueError('non-finite audio on ' + name)
    phrase = audio['phrase']
    mono = phrase.mean(1)
    drop = float(b.db(np.mean(phrase**2)) - b.db(np.mean(mono**2)))
    ref = audio['ref']
    change = {i: b.peak_db(x-ref) - b.peak_db(ref) for i,x in audio.items() if x.shape==ref.shape and i!='ref'}
    delta_lu = [b.lufs(audio[str(i)])-b.lufs(ref) for i in range(1,9)]
    # Normalize spectra and amplitude contours over the common passage.
    powers, freqs = b.stft_pow(audio['common'], 8192, 4096)
    bands = b.bands(powers, freqs).sum(0)
    env = b.env_db(audio['common'], 2400)
    stats = dict(key=key, lufs=b.lufs(phrase), peak=true_peak(phrase), stress=true_peak(audio['stress']),
                 mono=drop, velocity=b.lufs(ref)-b.lufs(audio['vel']), change=change, macroLU=delta_lu,
                 spectrum=b.db(bands/bands.max()).tolist(), envelope=(env-env.max()).tolist())
    sf.write(dest/f'{name}.wav', phrase, b.SR, 'PCM_24')
    (dest/f'{name}.json').write_text(json.dumps(stats))
    return name


def compare(sounds):
    pairs = []
    for n, m in itertools.combinations(sounds, 2):
        a, c = sounds[n], sounds[m]
        def distance(field):
            x, y = np.array(a[field]), np.array(c[field])
            active = np.maximum(x,y) > -40
            return float(np.sqrt(np.mean(np.clip(x[active]-y[active],-24,24)**2)))
        tone, contour = distance('spectrum'), distance('envelope')
        pairs.append((float(np.hypot(tone, .5*contour)), n, m, tone, contour))
    return sorted(pairs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bank',type=Path)
    ap.add_argument('dest',type=Path)
    ap.add_argument('--bench', default=os.environ.get('PRESET_BENCH', b.ROOT+'/build/PresetBench_artefacts/Release/PresetBench'))
    ap.add_argument('--jobs',type=int,default=14)
    args = ap.parse_args()
    dest = args.dest.resolve()
    dest.mkdir(exist_ok=True, parents=True)
    bank = [p for p in ET.parse(args.bank).getroot() if p.get('category') != 'Init']
    if len(bank)!=250 or len(set(p.get('name').casefold() for p in bank))!=250:
        raise ValueError('expected 250 named sounds')
    engine = b.Bench(str(args.bank.resolve()),args.bench,args.jobs)
    build = hashlib.sha256(Path(args.bench).read_bytes()+Path(__file__).read_bytes()+Path(b.__file__).read_bytes()).digest()
    tasks = []
    for p in bank:
        n = p.get('name')
        key = hashlib.sha256(build+ET.tostring(p)).hexdigest()
        cached = dest/f'{n}.json'
        if cached.exists() and (dest/f'{n}.wav').exists() and json.loads(cached.read_text())['key']==key: continue
        tasks.append((n,key,plan(engine,n,b.role_of(p.get('category'))),dest))
    print('Rendering',len(tasks),'patches',flush=True)
    try:
        if tasks:
            engine.run()
            with ProcessPoolExecutor(args.jobs) as pool:
                list(pool.map(measure,tasks))
    finally:
        shutil.rmtree(engine.tmp)
    sounds = {p.get('name'):json.loads((dest/(p.get('name')+'.json')).read_text()) for p in bank}
    pairs = compare(sounds)
    (dest/'pairs.json').write_text(json.dumps(pairs))
    print(len(pairs), 'pairs, closest',pairs[:6])
    for field in ('lufs','peak','stress','mono','velocity'):
        values = [p[field] for p in sounds.values()]
        print(field, 'min/median/max',np.round([min(values),np.median(values),max(values)],2))
    issues = 0
    for name,s in sounds.items():
        dead = [i for i,v in s['change'].items() if v < -45]
        if dead or s['peak'] > -.5 or s['stress'] > -.5 or s['mono'] > 3 or not -20 < s['lufs'] < -12:
            issues += 1
            print(name,dead,'LUFS / peak / stress / mono',np.round([s[k] for k in ('lufs','peak','stress','mono')],2))
    if issues or pairs[0][0] < 2:
        raise SystemExit('Review the renders above')


if __name__ == '__main__':
    main()

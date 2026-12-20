#!/usr/bin/env python3
"""Measure every preset in a bank: tuning, balance, movement, dynamics, register, space, mono safety and macro limits.

    tools/presets/bench.py <bank.xml> [--bench path/to/PresetBench] [--only name,name] [--json out.json] [--brief]

Renders through tools/PresetBench (the real engine, offline). Nothing here can say whether a patch is beautiful;
it finds the ones that are out of tune, muddy, harsh, static, too loud, or unsafe when pushed.
"""
import argparse, json, os, subprocess, sys, tempfile, xml.etree.ElementTree as ET
import numpy as np
from scipy.signal import lfilter, butter, sosfilt, sosfiltfilt, hilbert, get_window

SR = 48000
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# ---------------------------------------------------------------- roles
ROLE = {'sub': 'bass', 'bass': 'bass', 'lead': 'lead', 'keys': 'keys', 'pluck': 'keys', 'arp': 'keys', 'pulse': 'keys',
        'bell': 'keys', 'pad': 'pad', 'strings': 'pad', 'vox': 'pad', 'choir': 'pad', 'drone': 'drone', 'texture': 'drone',
        'fx': 'drone', 'impact': 'impact', 'cinematic': 'impact', 'club': 'keys', 'init': 'pad'}


def role_of(category):
    return ROLE.get(category.lower().split()[-1], 'pad')


SPEC = {  # root note, held chord, register notes, audition phrase (at, len, note)
    'bass':   dict(root=33, chord=[33], reg=[26, 33, 40, 45], phrase=[(0, .9, 33), (1, .45, 33), (1.5, .45, 36), (2, 1.8, 28), (4, .9, 31), (5, .45, 33), (5.5, 1.5, 26)]),
    'lead':   dict(root=69, chord=[69], reg=[57, 64, 72, 79, 84], phrase=[(0, .8, 72), (.9, .4, 75), (1.4, 1.2, 79), (2.8, .4, 77), (3.3, .4, 75), (3.8, 2.2, 72)]),
    'keys':   dict(root=60, chord=[48, 60, 63, 67], reg=[36, 48, 60, 72, 84], phrase=[(0, .5, 60), (0, .5, 63), (0, .5, 67), (.75, .3, 70), (1.25, .5, 58), (1.25, .5, 62), (1.25, .5, 65), (2, .3, 74), (2.5, .5, 56), (2.5, .5, 60), (2.5, .5, 63), (3.25, .3, 67), (3.75, 1.5, 55), (3.75, 1.5, 58), (3.75, 1.5, 62)]),
    'pad':    dict(root=48, chord=[48, 55, 58, 62], reg=[36, 48, 60, 72], phrase=[(0, 3.4, 48), (0, 3.4, 55), (0, 3.4, 63), (3.6, 2.6, 46), (3.6, 2.6, 53), (3.6, 2.6, 62)]),
    'drone':  dict(root=36, chord=[36, 43, 48], reg=[31, 36, 48, 60], phrase=[(0, 3.4, 48), (0, 3.4, 55), (0, 3.4, 63), (3.6, 2.6, 46), (3.6, 2.6, 53), (3.6, 2.6, 62)]),
    'impact': dict(root=36, chord=[36, 43, 48], reg=[29, 36, 48], phrase=[(0, 3, 36), (0, 3, 43), (0, 3, 48), (3.3, 2.5, 32), (3.3, 2.5, 39), (3.3, 2.5, 44)]),
}

# ---------------------------------------------------------------- measures
def db(x): return 10.0 * np.log10(np.maximum(x, 1e-20))


_KB = (np.array([1.53512485958697, -2.69169618940638, 1.19839281085285]), np.array([1, -1.69065929318241, 0.73248077421585]))
_KH = (np.array([1.0, -2.0, 1.0]), np.array([1, -1.99004745483398, 0.99007225036621]))


def lufs(x):
    ms = 0
    for c in range(2):
        y = lfilter(*_KH, lfilter(*_KB, x[:, c])) ** 2
        cs = np.concatenate([[0], np.cumsum(y)])
        a = np.arange(0, len(y) - 19200 + 1, 4800)
        ms = ms + (cs[a + 19200] - cs[a]) / 19200
    l = -0.691 + db(ms)
    g = ms[l > -70]
    if len(g) == 0: return -120.0
    r = -0.691 + db(g.mean()) - 10
    g = ms[(l > -70) & (l > r)]
    return float(-0.691 + db(g.mean()))


def peak_db(x): return float(20 * np.log10(np.abs(x).max() + 1e-12))


def stft_pow(x, n=8192, hop=2048):
    w = get_window('hann', n)
    if x.ndim == 1: x = x[:, None]
    if len(x) < n: x = np.pad(x, ((0, n - len(x)), (0, 0)))
    idx = np.arange(0, len(x) - n + 1, hop)
    return np.array([(np.abs(np.fft.rfft(x[i:i + n] * w[:, None], axis=0)) ** 2).sum(1) for i in idx]), np.fft.rfftfreq(n, 1 / SR)


CENT = 31.5 * 2 ** (np.arange(0, 28) / 3)


def bands(P, f):
    out = np.zeros((len(P), len(CENT)))
    for b, c in enumerate(CENT):
        s = (f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))
        out[:, b] = P[:, s].sum(1) if s.any() else 0
    return out + 1e-20


def band_ratio(P, f, lo, hi):
    p = P.sum(0)
    return float(db(p[(f >= lo) & (f < hi)].sum() / p[(f > 20)].sum()))


def sharpness(P, f):
    """Aures-style sharpness (acum-like): how far up the Bark scale the loudness sits."""
    z = 13 * np.arctan(.00076 * f) + 3.5 * np.arctan((f / 7500) ** 2)
    p = P.mean(0)
    n = np.array([p[(z >= k) & (z < k + 1)].sum() for k in range(24)])
    n = (n / n.sum() + 1e-9) ** 0.23 - (1e-9) ** 0.23
    zz = np.arange(24) + .5
    g = np.where(zz <= 15.8, 1.0, .15 * np.exp(.42 * (zz - 15.8)) + .85)
    return float(.11 * (n * g * zz).sum() / n.sum())


def roughness(x):
    """Vassilakis roughness of the strongest spectral peaks (level-normalised)."""
    P, f = stft_pow(x, 16384, 8192)
    a = np.sqrt(P.mean(0))
    k = np.where((a[1:-1] > a[:-2]) & (a[1:-1] > a[2:]))[0] + 1
    k = k[(f[k] > 30) & (f[k] < 10000)]
    k = k[np.argsort(-a[k])][:60]
    F, A = f[k], a[k] / np.sqrt((a[k] ** 2).sum())
    if len(F) < 2: return 0.0
    f1, f2 = np.minimum.outer(F, F), np.maximum.outer(F, F)
    a1, a2 = np.minimum.outer(A, A), np.maximum.outer(A, A)
    s = .24 / (.0207 * f1 + 18.96)
    d = f2 - f1
    r = (a1 * a2) ** .1 * .5 * (2 * a1 / (a1 + a2)) ** 3.11 * (np.exp(-3.5 * s * d) - np.exp(-5.75 * s * d))
    return float(np.triu(r * a1 * a2 * 100, 1).sum())


def pitch_stats(x, note):
    """Mean offset and wobble (cents) of the strongest of the first harmonics."""
    hz = 440 * 2 ** ((note - 69) / 12)
    m = x.mean(1)
    n = 1 << int(np.ceil(np.log2(len(m)))) if len(m) else 1
    S = np.abs(np.fft.rfft(m * get_window('hann', len(m)), n * 2))
    f = np.fft.rfftfreq(n * 2, 1 / SR)
    best = None
    for k in (1, 2, 3, 4):
        s = (f > hz * k * .965) & (f < hz * k * 1.036)
        if not s.any() or hz * k > 8000: continue
        e = S[s].max()
        if best is None or e > best[0] * 1.5: best = (e, k)
    if best is None: return 0.0, 0.0, 0
    k = best[1]
    sos = butter(2, [hz * k * .95, hz * k * 1.052], 'bandpass', fs=SR, output='sos')
    y = hilbert(sosfiltfilt(sos, m))
    e = np.abs(y)
    inst = np.diff(np.unwrap(np.angle(y))) * SR / (2 * np.pi)
    ok = e[1:] > e.max() * .25
    inst = inst[ok]
    if len(inst) < 2000: return 0.0, 0.0, k
    inst = np.convolve(inst, np.ones(1200) / 1200, 'valid')[::240]
    c = 1200 * np.log2(np.clip(inst, 1, None) / (hz * k))
    return float(np.median(c)), float((np.percentile(c, 90) - np.percentile(c, 10)) / 2), k


def env_db(x, win=480):
    e = (x ** 2).sum(1)
    n = len(e) // win
    return db(e[:n * win].reshape(n, win).mean(1))


def shape(x):
    P, f = stft_pow(x.mean(1), 4096, 2048)   # the mono sum, as the release gate sees it
    B = bands(P, f)
    mean = B.mean(0)
    sh = db(mean / mean.sum())
    motion = np.sqrt(((db(B) - db(mean)) ** 2).mean(0))
    fl = db(B.max()) - 80
    L = np.maximum(db(B), fl)
    flux = np.minimum(np.abs(np.diff(L, axis=0)), 6).mean(0) if len(L) > 1 else np.zeros(len(CENT))
    return sh, motion, flux


def dist(a, b, ref):
    s = ref > ref.max() - 40
    return float(np.sqrt((np.clip(a[s] - b[s], -24, 24) ** 2).mean()))


def timbre_change(x, y):
    a, b = shape(x), shape(y)
    return max(dist(a[i], b[i], a[0]) for i in range(3))


# ---------------------------------------------------------------- jobs
class Bench:
    def __init__(self, bank, exe, procs=12):
        self.bank, self.exe, self.procs = bank, exe, procs
        self.tmp = tempfile.mkdtemp(prefix='vbench_')
        self.jobs, self.n = [], 0

    def add(self, preset, secs, notes, mw=0, at=0, sets=None, bpm=100, moves=()):
        out = os.path.join(self.tmp, f'{self.n}.f32'); self.n += 1
        s = ';'.join(f'{k}={v}' for k, v in (sets or {}).items())
        nt = ';'.join(f'{a:.4f},{l:.4f},{n},{v:.4f}' for a, l, n, v in notes)
        cc = ';'.join(f'{a:.4f},{c},{v:.4f}' for a, c, v in moves)
        self.jobs.append((secs, out, '\t'.join([preset, out, f'{secs}', f'{mw}', f'{at}', f'{bpm}', s, nt] + ([cc] if cc else []))))
        return out

    def run(self):
        order = sorted(range(len(self.jobs)), key=lambda i: -self.jobs[i][0])
        chunks = [[] for _ in range(self.procs)]
        for j, i in enumerate(order): chunks[j % self.procs].append(self.jobs[i][2])
        ps = []
        for c in chunks:
            if not c: continue
            p = subprocess.Popen([self.exe, self.bank], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            ps.append((p, '\n'.join(c) + '\n'))
        import threading
        res = []
        def go(p, t): res.append((p, *p.communicate(t)))
        th = [threading.Thread(target=go, args=a) for a in ps]
        [t.start() for t in th]; [t.join() for t in th]
        self.time, self.clips = {}, {}
        for p, o, e in res:
            if p.returncode != 0: sys.exit('PresetBench failed: ' + e[-2000:])
            for l in o.splitlines():
                t = l.split('\t')
                if t[0] == 'ok':
                    self.time[t[1]] = float(t[2])
                    if len(t) >= 4: self.clips[t[1]] = int(t[3])
        self.jobs = []

    def get(self, out):
        return np.fromfile(out, np.float32).reshape(-1, 2).astype(np.float64)


def plan(b, name, role):
    s = SPEC[role]; r = s['root']; ch = s['chord']; V = 100 / 127
    j = {}
    j['phrase'] = b.add(name, 8.0, [(a, l, n, .75) for a, l, n in s['phrase']])
    j['note'] = b.add(name, 7.5, [(0, 4.0, r, V)])
    j['chord'] = b.add(name, 7.5, [(0, 4.0, n, V) for n in ch])
    j['reg'] = b.add(name, 1.6 * len(s['reg']) + .5, [(1.6 * i, 1.1, n, V) for i, n in enumerate(s['reg'])])
    j['chrom'] = b.add(name, 24 * .45, [(i * .45, .38, r - 5 + i, V) for i in range(24)])
    short = [(0, 1.6, n, V) for n in ch] + [(2.0, .3, ch[0], V), (2.5, .9, ch[-1], V)]
    j['base'] = b.add(name, 4.0, short)
    j['vlo'] = b.add(name, 4.0, [(a, l, n, .32) for a, l, n, _ in short])
    j['vhi'] = b.add(name, 4.0, [(a, l, n, 1.0) for a, l, n, _ in short])
    j['mw'] = b.add(name, 4.0, short, mw=1)
    j['at'] = b.add(name, 4.0, short, at=1)
    for m in range(1, 9): j[f'm{m}'] = b.add(name, 4.0, short, sets={f'macro{m}': 1})
    j['max'] = b.add(name, 4.0, [(a, l, n, 1.0) for a, l, n, _ in short], mw=1, at=1, sets={f'macro{m}': 1 for m in range(1, 9)})
    return j


def measure(b, name, role, j):
    g = {k: b.get(v) for k, v in j.items()}
    s = SPEC[role]; M = dict(name=name, role=role)
    ph = g['phrase']
    M['lufs'] = lufs(ph); M['peak'] = peak_db(ph)
    M['note_peak'] = peak_db(g['note']); M['chord_peak'] = peak_db(g['chord'])
    st = g['chord'][int(.35 * SR):int(3.9 * SR)]
    if role in ('keys', 'impact'): st = g['chord'][0:int(3.9 * SR)]
    P, f = stft_pow(st)
    M['sub'] = band_ratio(P, f, 20, 80); M['low'] = band_ratio(P, f, 80, 200); M['mud'] = band_ratio(P, f, 200, 400)
    M['mid'] = band_ratio(P, f, 400, 2000); M['harsh'] = band_ratio(P, f, 2000, 5000); M['air'] = band_ratio(P, f, 5000, 18000)
    M['sharp'] = sharpness(P, f); M['rough'] = roughness(st)
    B = bands(P, f); tot = B.sum(1); keep = tot > tot.max() * 1e-3
    Bn = db(B[keep] / tot[keep, None]); w = Bn.mean(0) > Bn.mean(0).max() - 25
    M['life'] = float(Bn[:, w].std(0).mean()) if keep.sum() > 2 else 0.0
    M['amp_wobble'] = float(db(tot[keep]).std())
    n = g['note']
    M['cents'], M['wobble'], M['harm'] = pitch_stats(n[int(.4 * SR):int(3.8 * SR)] if role not in ('keys', 'impact') else n[int(.05 * SR):int(1.8 * SR)], s['root'])
    e = env_db(n); pk = e.max(); ip = int(e.argmax())
    M['attack'] = float(np.argmax(e > pk - 6) * 10)
    sus = e[350:400].mean() if len(e) > 400 else pk
    M['sustain'] = float(sus - pk)
    after = e[400:]; ref = e[395:400].mean()
    below = np.where(after < ref - 30)[0]
    M['tail'] = float(below[0] * 10 if len(below) else len(after) * 10)
    M['silent_end'] = float(e[-20:].mean())
    # register evenness (K-weighted) and chromatic hot spots
    rg = g['reg']; lv = []
    for i in range(len(s['reg'])):
        seg = rg[int(1.6 * i * SR):int((1.6 * i + 1.1) * SR)]
        y = np.stack([lfilter(*_KH, lfilter(*_KB, seg[:, c])) for c in range(2)], 1)
        lv.append(db((y ** 2).mean()))
    M['reg'] = [float(v - lv[0]) for v in lv]; M['reg_span'] = float(max(lv) - min(lv))
    cs = []
    for i in range(24):
        seg = g['chrom'][int(i * .45 * SR):int((i * .45 + .38) * SR)]
        cs.append(db((seg ** 2).mean()))
    cs = np.array(cs); sm = np.convolve(np.pad(cs, 3, 'edge'), np.ones(7) / 7, 'valid')
    M['hot'] = float((cs - sm).max())
    # stereo
    x = g['chord'][:int(5 * SR)]; m, sd = x.mean(1), (x[:, 0] - x[:, 1]) / 2
    M['width'] = float(db((sd ** 2).mean() / ((m ** 2).mean() + 1e-20)))
    M['mono_drop'] = float(db((x ** 2).sum() / 2) - db((m ** 2).sum()))
    so = butter(4, 120, 'low', fs=SR, output='sos')
    xl = sosfilt(so, x, axis=0); M['low_side'] = float(db((((xl[:, 0] - xl[:, 1]) / 2) ** 2).mean() / ((m ** 2).mean() + 1e-20)))
    # expression
    M['vel_tim'] = timbre_change(g['vlo'], g['vhi']); M['vel_db'] = lufs(g['vhi']) - lufs(g['vlo'])
    lb = lufs(g['base']); P0, f0 = stft_pow(g['base']); sh0 = sharpness(P0, f0)
    for k in ('mw', 'at'):
        M[k + '_tim'] = timbre_change(g['base'], g[k]); M[k + '_db'] = lufs(g[k]) - lb
        M[k + '_sharp'] = sharpness(*stft_pow(g[k])) - sh0
    M['mac_tim'] = [timbre_change(g['base'], g[f'm{i}']) for i in range(1, 9)]
    M['mac_db'] = [lufs(g[f'm{i}']) - lb for i in range(1, 9)]
    M['mac_sharp'] = [sharpness(*stft_pow(g[f'm{i}'])) - sh0 for i in range(1, 9)]
    M['mac_peak'] = [peak_db(g[f'm{i}']) for i in range(1, 9)]
    M['max_peak'] = peak_db(g['max']); M['max_lufs'] = lufs(g['max']) - lb; M['max_sharp'] = sharpness(*stft_pow(g['max']))
    dw = g['chord'][int(.5 * SR):int(3.9 * SR)]; hw = get_window('blackmanharris', len(dw))[:, None]; M['dc'] = float(20 * np.log10(np.abs((dw * hw).sum(0) / hw.sum()).max() + 1e-12))
    M['cpu'] = float(b.time[j['chord']] / 7.5 * 100)
    P1, f1 = stft_pow(ph, 4096, 2048); B1 = bands(P1, f1).mean(0); M['shape'] = [float(v) for v in db(B1 / B1.sum())]
    E = env_db(ph, 2400); M['env'] = [float(v) for v in (E - E.max())]
    M['finite'] = bool(all(np.isfinite(v).all() for v in g.values()))
    return M


def problems(M):
    r, out = M['role'], []
    falls = M['role'] == 'impact'
    def bad(c, t):
        if c: out.append(t)
    bad(not M['finite'], 'NaN')
    bad(abs(M['lufs'] + 16) > .9, f"lufs {M['lufs']:.1f}")
    bad(M['note_peak'] > -3.0, f"note peak {M['note_peak']:.1f}")
    bad(M['peak'] > -1.5, f"phrase peak {M['peak']:.1f}")
    if r != 'impact': bad(abs(M['cents']) > (10 if r == 'bass' else 7), f"tuning {M['cents']:+.0f}ct")
    bad(M['wobble'] > 22 and not falls, f"wobble {M['wobble']:.0f}ct")
    lim = {'bass': 2.0, 'lead': 2.5, 'keys': 2.2, 'pad': 1.9, 'drone': 2.0, 'impact': 2.2}[r]
    bad(M['sharp'] > lim, f"harsh sharp {M['sharp']:.2f}")
    bad(M['harsh'] > {'lead': -5, 'keys': -8}.get(r, -9), f"2-5k {M['harsh']:.1f}")
    bad(M['air'] > -9, f"air {M['air']:.1f}")
    if r != 'bass': bad(M['mud'] > -.7, f"mud {M['mud']:.1f}")
    if r in ('lead', 'keys', 'pad'): bad(M['sub'] > -12, f"sub {M['sub']:.1f}")
    bad(M['rough'] > (5.6 if r == 'impact' else 4.5) and not falls, f"rough {M['rough']:.1f}")
    if r in ('pad', 'drone'): bad(M['life'] < .8, f"static {M['life']:.2f}")
    if r == 'lead': bad(M['life'] < .4, f"static {M['life']:.2f}")
    bad(M['reg_span'] > (10.5 if r in ('pad', 'keys', 'lead', 'drone') else 8), f"register {M['reg_span']:.1f}dB")
    bad(M['hot'] > 3.5, f"hot note +{M['hot']:.1f}")
    bad(M['mono_drop'] > 2.0, f"mono -{M['mono_drop']:.1f}")
    bad(M['low_side'] > -30, f"low side {M['low_side']:.0f}")
    bad(M['vel_tim'] < 1.2, f"vel timbre {M['vel_tim']:.1f}"); bad(not 2.4 < M['vel_db'] < 16, f"vel {M['vel_db']:.1f}dB")
    for k in ('mw', 'at'):
        bad(M[k + '_tim'] < 1.2, f"{k} weak {M[k + '_tim']:.1f}"); bad(abs(M[k + '_db']) > 5, f"{k} {M[k + '_db']:+.1f}LU")
    for i in range(8):
        bad(M['mac_tim'][i] < 1.2, f"M{i+1} weak {M['mac_tim'][i]:.1f}"); bad(abs(M['mac_db'][i]) > 5, f"M{i+1} {M['mac_db'][i]:+.1f}LU")
        bad(M['mac_peak'][i] > -.8, f"M{i+1} peak {M['mac_peak'][i]:.1f}")
    bad(M['max_peak'] > -.5, f"max peak {M['max_peak']:.1f}"); bad(M['max_lufs'] > 7, f"max +{M['max_lufs']:.1f}LU")
    bad(M['max_sharp'] > 3.0, f"max sharp {M['max_sharp']:.2f}")
    bad(M['dc'] > -70, f"dc {M['dc']:.0f}")
    bad(M['cpu'] > 25, f"cpu {M['cpu']:.0f}%")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bank'); ap.add_argument('--bench', default=os.environ.get('PRESET_BENCH', ROOT + '/build/PresetBench_artefacts/Release/PresetBench'))
    ap.add_argument('--only'); ap.add_argument('--json'); ap.add_argument('--procs', type=int, default=12); ap.add_argument('--brief', action='store_true')
    a = ap.parse_args()
    r = ET.parse(a.bank).getroot()
    only = set(a.only.split(',')) if a.only else None
    items = [(p.get('name'), role_of(p.get('category'))) for p in r if (p.get('name') in only or p.get('category') in only if only else p.get('category') != 'Init')]
    b = Bench(os.path.abspath(a.bank), a.bench, a.procs)
    jobs = {n: plan(b, n, ro) for n, ro in items}
    b.run()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(a.procs) as ex:
        res = list(ex.map(measure, [b] * len(items), [n for n, _ in items], [ro for _, ro in items], [jobs[n] for n, _ in items]))
    import shutil; shutil.rmtree(b.tmp)
    nb = 0
    for M in res:
        pr = problems(M); M['problems'] = pr; nb += bool(pr)
        if a.brief and not pr: continue
        print(f"{M['name'][:20]:20s} {M['role'][:4]} nP{M['note_peak']:5.1f} cP{M['chord_peak']:5.1f} g| {M['sub']:4.0f} {M['low']:5.1f} {M['mud']:5.1f} {M['mid']:5.1f} {M['harsh']:5.1f} {M['air']:5.1f} sh{M['sharp']:4.2f} ro{M['rough']:3.1f} li{M['life']:3.1f} {M['cents']:+3.0f}~{M['wobble']:2.0f} at{M['attack']:4.0f} su{M['sustain']:5.1f} tl{M['tail']:4.0f} rg{M['reg_span']:4.1f} hot{M['hot']:3.1f} w{M['width']:4.0f} md{M['mono_drop']:3.1f} v{M['vel_tim']:.1f}/{M['vel_db']:.0f} mw{M['mw_tim']:.1f}/{M['mw_db']:+.0f} at{M['at_tim']:.1f}/{M['at_db']:+.0f} m {' '.join(f'{t:.1f}/{l:+.0f}' for t, l in zip(M['mac_tim'], M['mac_db']))} X{M['max_lufs']:+.0f} c{M['cpu']:.0f}" + ('\n      !! ' + '; '.join(pr) if pr else '  ok'))
    print(f'{len(res)} presets, {nb} with findings')
    if a.json: json.dump(res, open(a.json, 'w'))


if __name__ == '__main__': main()

"""Authoring layer for the factory bank.

A patch starts from CLEAN: every module off, nothing inherited from the plug-in's defaults. Modulation is written as
"where the parameter should end up", in its own units, and turned into the engine's normalised amounts here:

    flt_a_cut=900                          the panel value
    vel=dict(flt_a_cut='x2')               at full velocity the cutoff reaches 1800 Hz
    macros=[('OPEN', dict(flt_a_cut=6000)) at full macro it reaches 6 kHz, and can never go further
    lfo1=lfo('Wander', hz=.1, to=dict(wt_morph='+.2'))   swings the morph by ±.2
"""
import json, math, os, re, xml.sax.saxutils as sx

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))


class Spec:
    def __init__(s, id, name, type, mn, mx, df, ctr, stp, unit, ch):
        s.id, s.name, s.type, s.mn, s.mx, s.df, s.ctr = id, name, type, mn, mx, df, ctr
        s.choices = ch.split('|') if ch and not ch.startswith('@') else None
        s.kind = ch
        s.skew = math.log(.5) / math.log((ctr - mn) / (mx - mn)) if ctr > mn and ctr < mx and ctr > 0 else 1.0

    def norm(s, v):
        v = min(max(v, s.mn), s.mx)
        return ((v - s.mn) / (s.mx - s.mn)) ** s.skew


def load_specs():
    src = open(ROOT + '/Source/Parameters.h').read()
    num = lambda t: float(t.strip().rstrip('f'))
    out = {}
    for m in re.finditer(r'F \((\w+),\s*"([^"]*)",\s*(\w+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*(\w+),\s*"([^"]*)"\)', src):
        g = m.groups()
        mx = 1e9 if 'kNumTables' in g[4] else num(g[4])
        out[g[0]] = Spec(g[0], g[1], g[2], num(g[3]), mx, num(g[5]), num(g[6]), num(g[7]), g[8], g[9])
    return out


def load_tables():
    src = open(ROOT + '/Source/dsp/TableList.h').read()
    return {'Vessel'} | {f'{c} - {n}' for c, n in re.findall(r'\{ "([^"]+)", "([^"]+)", "[^"]+", \d+ \}', src)}


SPECS, TABLES = load_specs(), load_tables()
BANNED = ('moog', 'roland', 'juno', 'jupiter', 'prophet', 'korg', 'rhodes', 'wurli', 'fender', 'gibson', 'nord', 'serum', 'massive', 'vital',
          'fairlight', 'sh101', 'ms20', 'fm8', 'diva', 'jp800', 'oberheim', 'yamaha', 'dx7', 'mellotron', 'hammond', 'leslie', 'solina', 'virus', '303')

# everything off, neutral, mono-safe
CLEAN = dict(
    sub_on='Off', sub1_oct='-1', sub2_oct='-2', sub1_level=0, sub2_level=0, sub1_shape=0, sub2_shape=0, sub_weight=0, sub_send=0,
    wt_on='On', wt_level=.6, wt_morph=0, wt_pw=.5, wt_pwm=0, wt_pwm_rate=.3, wt_oct='0', wt_semi=0, wt_fine=0, wt_drift=.15, wt_table='Vessel',
    drone_on='Off', noise_on='Off', noise_hiss=0, noise_crackle=0, gran_on='Off', gran_mix=0,
    voice_mode='Poly', glide=0, amp_a=5, amp_d=400, amp_s=.8, amp_r=250,
    tube_on='Off', tube_drive=.1, tube_bias=.1, tube_mix=1, bias_on='Off', crush_on='Off', crush_mix=1, vhs_on='Off', vhs_wow=0, vhs_flutter=0, vhs_drift=0, vhs_age=0, tape_mode='Off',
    flt_on='On', flt_route='A Only', flt_a_cut=2000, flt_a_res=.1, flt_drive=.1, flt_env=0, flt_key=.5, fenv_a=5, fenv_d=500, fenv_s=.4, fenv_r=400,
    envf_on='Off', unmask_on='Off', form_on='Off', res_on='Off', fm_on='Off', fm_index=0,
    z_on='Off', conv_on='Off', verb_on='On', verb_size=.6, verb_decay=3, verb_damp=.5, verb_mod=.35, verb_pre=20, verb_low=220, verb_mix=.14,
    haas_on='Off', v2_bbd_mode='Off', ott_on='Off', mono_on='On', mono_freq=140, duck_on='Off', exc_on='Off', clip_on='On', clip_ceiling=-1.0, out_gain=0,
    lfo2_shape='Sine', lfo2_sync='Off', lfo3_shape='Sine', vel_amp=.55, v2_organic_mono='On')


def lfo(shape='Sine', hz=.2, div=None, to=None, mode='Free', phase=0, fade=0, smooth=0, uni=False, warp=0):
    return dict(shape=shape, hz=hz, div=div, to=to or {}, mode=mode, phase=phase, fade=fade, smooth=smooth, uni=uni, warp=warp)


BANK = []

# Knob order on every patch: tone, character, motion, drive, weight or width, shade, shape, space.
# The patches are written tone, character, shape, space, motion, drive, ...; this is where each one lands.
KNOBS = (0, 1, 4, 5, 6, 7, 2, 3)


class PresetError(Exception): pass


def target(base, t):
    if isinstance(t, str):
        if t[0] == 'x': return base * float(t[1:])
        return base + float(t)
    return t


def amount(id, base, t, who):
    s = SPECS[id]
    if s.type != 'Float': raise PresetError(f'{who}: {id} cannot be modulated')
    a = s.norm(target(base, t)) - s.norm(base)
    if abs(a) < .004: raise PresetError(f'{who}: {id} does not move ({base} -> {t})')
    return max(-1.0, min(1.0, a))


def preset(name, category, tags, desc, macros, vel, mw, at, xy, lfo1=None, lfo2=None, lfo3=None, **p):
    if any(b['name'] == name for b in BANK): raise PresetError('duplicate ' + name)
    v = dict(CLEAN); v.update(p)
    for k in p:
        if k not in SPECS: raise PresetError(f'{name}: no parameter {k}')
    if v['wt_table'] not in TABLES: raise PresetError(f"{name}: no table {v['wt_table']}")
    num = lambda id: float(v[id]) if id in v else SPECS[id].df
    if len(macros) != 8: raise PresetError(f'{name}: {len(macros)} macros')
    macros = [macros[i] for i in KNOBS]
    for n, l in ((1, lfo1), (2, lfo2), (3, lfo3)):
        if not l: continue
        v[f'lfo{n}_shape'] = l['shape']; v[f'lfo{n}_mode'] = l['mode']; v[f'lfo{n}_warp'] = l['warp']; v[f'lfo{n}_phase'] = l['phase']
        v[f'lfo{n}_fade'] = l['fade']; v[f'lfo{n}_smooth'] = l['smooth']; v[f'lfo{n}_uni'] = 'On' if l['uni'] else 'Off'
        if l['div']: v[f'lfo{n}_sync'] = 'On'; v[f'lfo{n}_div'] = l['div']
        else: v[f'lfo{n}_sync'] = 'Off'; v[f'lfo{n}_rate'] = l['hz']
        for i, (d, t) in enumerate(l['to'].items(), 1):
            if i > 4: raise PresetError(f'{name}: lfo{n} has too many routes')
            v[f'lfo{n}_dest{i}'] = d
            v[f'lfo{n}_amt{i}'] = max(-1, min(1, amount(d, num(d), t, f'{name} lfo{n}') * (1 if l['uni'] else 2)))
    for src, r in (('vel', vel), ('mw', mw), ('at', at)):
        if not 1 <= len(r) <= 2: raise PresetError(f'{name}: {src} needs one or two routes')
        for i, (d, t) in enumerate(r.items(), 1): v[f'{src}_dest{i}'] = d; v[f'{src}_amt{i}'] = amount(d, num(d), t, f'{name} {src}')
    for ax, (lab, r) in zip('xy', xy):
        for i, (d, t) in enumerate(r.items(), 1): v[f'v2_xy_{ax}_dest{i}'] = d; v[f'v2_xy_{ax}_amt{i}'] = amount(d, num(d), t, f'{name} xy')
    for m, (lab, r) in enumerate(macros, 1):
        if not 1 <= len(r) <= 6: raise PresetError(f'{name}: macro {lab} routes')
        if len(lab) > 10: raise PresetError(f'{name}: macro label {lab}')
        for i, (d, t) in enumerate(r.items(), 1): v[f'mac{m}_dest{i}'] = d; v[f'mac{m}_amt{i}'] = amount(d, num(d), t, f'{name} {lab}')
    for id, x in v.items():
        s = SPECS[id]
        if s.type == 'Bool' and x not in ('On', 'Off'): raise PresetError(f'{name}: {id}={x}')
        if s.type == 'Choice' and s.choices and str(x) not in s.choices: raise PresetError(f'{name}: {id}={x}')
        if s.type == 'Choice' and s.kind == '@dest' and (x not in SPECS or SPECS[x].type != 'Float'): raise PresetError(f'{name}: {id}={x}')
        if s.type == 'Float' and not s.mn <= float(x) <= s.mx: raise PresetError(f'{name}: {id}={x} outside {s.mn}..{s.mx}')
    text = ' '.join([name, category, tags, desc, str(v['wt_table'])] + [m[0] for m in macros] + [a[0] for a in xy]).lower()
    for b in BANNED:
        if re.search(r'\b' + re.escape(b), text): raise PresetError(f'{name}: third-party name "{b}"')
    labs = [m[0] for m in macros]
    if len(set(labs)) != 8: raise PresetError(f'{name}: repeated macro label')
    BANK.append(dict(name=name, category=category, tags=tags, desc=desc, macros=labs, xy=[a[0] for a in xy], v=v))


# ---------------------------------------------------------------- shorthand: macro moves that are safe on any patch
def space(mix=.34, **k): return dict(verb_mix=mix, **k)


def fmt(id, x):
    s = SPECS[id]
    if s.type != 'Float': return str(x)
    return f'{float(x):.6g}'


def write(path, presets, author='iisben', header='', first=''):
    lv = json.load(open(HERE + '/levels.json')) if os.path.exists(HERE + '/levels.json') else {}
    trims = json.load(open(HERE + '/macro_trims.json'))
    order = list(SPECS)
    o = ['<?xml version="1.0" encoding="UTF-8"?>', header, f'<VesselPresetBank version="2" author="{author}">', first.rstrip()]
    for b in presets:
        q = lambda t: sx.quoteattr(t)
        o.append(f'  <VesselPreset version="2" name={q(b["name"])} category={q(b["category"])} tags={q(b["tags"])} author="{author}"')
        o.append(f'                description={q(b["desc"])}')
        o.append(f'                macros={q("|".join(b["macros"]))} xyX={q(b["xy"][0])} xyY={q(b["xy"][1])}>')
        v = dict(b['v'])
        if b['name'] in lv:
            # Preserve output headroom for players. Make up quieter acoustic
            # frames at the multiband output before reaching for its input.
            gain = lv[b['name']]
            v['out_gain'] = min(8, gain)
            v['ott_out'] = min(12, max(0, gain - 8))
            v['ott_in'] = max(0, gain - 20)
        # Measured loudness correction at the end of the macro throw.
        # Use a regular, editable routing so saved patches remain self-contained.
        for knob, db in trims.get(b['name'], {}).items():
            slot = next((i for i in range(1, 7) if f'mac{knob}_dest{i}' not in v), None)
            if slot is None: raise PresetError(f"{b['name']} has no free slot on macro {knob}")
            v[f'mac{knob}_dest{slot}'] = 'out_gain'
            v[f'mac{knob}_amt{slot}'] = amount('out_gain', v['out_gain'], v['out_gain'] + db, b['name'])
        for id in order:
            if id in v:
                s = SPECS[id]
                o.append(f'    <P id="{id}" v={q(fmt(id, v[id]))}/>')
        o.append('  </VesselPreset>')
    o.append('</VesselPresetBank>')
    open(path, 'w').write('\n'.join(x for x in o if x) + '\n')

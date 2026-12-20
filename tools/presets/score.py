"""Read the performance score. Each row selects a source and frame, filter,
articulation, second layer, processing chain, movement and acoustic space.
Numbers are stable table menu IDs, not seeds. No random parameter generation.
"""
from pathlib import Path
import re

from dsl import SPECS, HERE, ROOT, preset, lfo

TABLES = ['Vessel'] + [f'{c} - {n}' for c, n in re.findall(
    r'\{ "([^"]+)", "([^"]+)", "[^"]+", \d+ \}', Path(ROOT, 'Source/dsp/TableList.h').read_text())]

# Amp ADSR, then ladder envelope depth, attack, decay, sustain and resonance.
SHAPES = {
    'mist': (1470, 3600, .83, 3750, .24, 3100, 4200, .48, .16),
    'bow': (365, 2800, .76, 1450, .14, 560, 1870, .33, .27),
    'rush': (110, 940, .9, 880, -.27, 820, 2500, .4, .38),
    'rise': (720, 3900, .94, 2900, .46, 2650, 3100, .72, .2),
    'reed': (42, 560, .68, 380, .18, 105, 790, .25, .33),
    'veil': (1980, 2400, .59, 5100, -.19, 700, 1700, .12, .11),
    'swell': (255, 3200, .36, 2280, .35, 830, 1950, .18, .3),
    'felt': (9, 3700, .18, 760, .19, 2, 630, .04, .08),
    'tine': (2, 2290, .06, 1030, .32, 1, 460, .13, .14),
    'wire': (3, 1470, .23, 410, .23, 15, 240, .05, .35),
    'glass': (5, 4200, .04, 1900, -.21, 290, 1770, .25, .19),
    'pipe': (16, 1200, .93, 260, -.12, 310, 950, .38, .17),
    'pin': (1, 395, .025, 155, .52, 1, 97, .06, .29),
    'snap': (1.5, 780, .055, 300, .39, 2, 330, .06, .47),
    'mallet': (3, 1210, .012, 650, .3, 4, 227, .13, .17),
    'pluck': (6, 1700, .09, 420, .43, 1, 720, .08, .23),
    'brass': (74, 1980, .81, 920, .42, 160, 1080, .32, .21),
    'horn': (290, 4000, .54, 1640, .26, 410, 3120, .3, .12),
    'slam': (1, 2850, .025, 1480, .51, 1, 340, .01, .13),
    'crack': (.6, 1180, .0, 480, .65, 1, 148, .08, .22),
    'wave': (9, 5800, .01, 2810, -.37, 1800, 2300, .18, .26),
    'slide': (8, 1800, .86, 330, .17, 56, 700, .21, .31),
    'call': (31, 1630, .67, 720, .31, 290, 640, .27, .28),
    'cry': (142, 2700, .83, 1200, -.19, 90, 1220, .27, .4),
    'cut': (2, 380, .42, 94, .41, 3, 175, .12, .39),
    'thud': (2, 1350, .21, 210, .34, 2, 130, .05, .24),
    'hold': (13, 2750, .95, 390, -.26, 670, 1310, .24, .16),
    'acid': (2, 650, .58, 83, .47, 1, 350, .17, .63),
    'boom': (4, 3800, .32, 810, .23, 2, 540, .0, .07),
    'gate': (6, 940, .97, 135, .11, 63, 280, .12, .24),
}

# Mix, RT60, size, predelay, damping, motion.
ROOMS = {
    'near': (.035, .69, .18, 5, .7, .09), 'loft': (.13, 1.58, .37, 14, .43, .18),
    'well': (.33, 6.6, .56, 45, .73, .26), 'nave': (.38, 8.3, .88, 37, .45, .39),
    'ice': (.29, 4.7, .7, 23, .19, .47), 'void': (.46, 13, .97, 91, .65, .56),
    'booth': (.08, 1.13, .24, 9, .64, .14), 'hall': (.225, 3.75, .63, 29, .57, .29),
    'orbit': (.285, 5.3, .84, 145, .42, .71), 'tile': (.18, 2.4, .32, 31, .24, .1),
}
# Ratio, index, attack index, decay, feedback and detune in cents.
FM = {
    'bronze': ('3.5', .11, .28, .37, .04, 16), 'reed': ('2', .105, .09, .12, .16, 0),
    'tine': ('5', .055, .25, .21, .02, 0), 'wire': ('7', .085, .16, .57, .13, -5),
    'glass': ('4', .12, .11, 1.2, 0, 2), 'clank': ('11', .08, .37, .105, .27, -37),
    'oxide': ('1', .23, .18, .44, .43, 0), 'hollow': ('2', .28, .08, .65, .035, 0),
    'buzz': ('3', .18, .24, .155, .31, 0), 'chime': ('9', .068, .14, 1.9, 0, 13),
    'split': ('1.5', .175, .16, .52, .21, -3), 'hammer': ('6', .035, .48, .058, .1, 0),
    'frost': ('8', .045, .095, 1.5, .11, 7), 'coil': ('1/2', .16, .19, .32, .25, 0),
}
# Amount, ring time, brightness, stiffness, position and striker.
MODES = {
    'String': (.32, 2.6, .64, .035, .122, .21), 'Tube': (.38, 1.8, .51, .18, .32, .19),
    'Gong': (.44, 5.2, .68, .38, .25, .64), 'Plate': (.38, 3.2, .65, .4, .09, .52),
    'Bell': (.41, 4.3, .58, .18, .17, .39), 'Bowl': (.48, 6.1, .48, .17, .29, .32),
    'Bar': (.47, 1.28, .53, .27, .39, .51), 'Membrane': (.55, 1.45, .34, .2, .26, .85),
}
# Grain length, density, transposition, reverse probability, spray, wet and stutter.
GRAINS = {
    'reverse': (310, 14, 0, 1, .31, .37, 0), 'shards': (54, 38, 12, .53, .54, .285, .2),
    'undertow': (390, 8, -12, .62, .32, .32, 0), 'choir': (280, 17, 7, .82, .4, .26, 0),
    'skip': (38, 51, 0, .21, .2, .41, .51), 'lace': (125, 21, 12, .68, .27, .31, 0),
    'dust': (18, 64, 19, .24, .78, .23, .15), 'drag': (178, 19, -5, .16, .24, .29, .22),
    'moth': (81, 28, -.12, .95, .63, .36, .34), 'prism': (192, 15, 24, .45, .33, .21, 0),
}
VOWELS = {'alto': (.36, -2, .13), 'bass': (3.56, -7, .33), 'air': (1.34, 4, .07),
          'mouth': (2.31, -1, .08), 'cello': (3.07, -3, .73), 'cry': (.12, 6, .28)}
CLOCK = {'p': 'Pump', 'g': 'Glitch', 'r': 'Ramp Down', 's': 'Stairs', 'q': 'Square',
         't': 'Triangle', 'h': 'S&H', 'w': 'Saw', 'b': 'Sine'}
STYLE = {'Cine': 'Cinematic', 'Witch': 'Witch House', 'IDM': 'IDM'}


def voice(name, category, recipe, settings, desc):
    table, frame, cutoff, shape, layer, colour, motion, room = recipe.split()
    style, role = category.split()
    bass, lead = role == 'Bass', role == 'Lead'
    struck = role in ('Impact', 'Pluck', 'Keys')
    long = role in ('Pad', 'Vox', 'Strings', 'Drone')
    a, d, s, r, env, fa, fd, fs, res = SHAPES[shape]
    mix, decay, size, pre, damp, mod = ROOMS[room]
    pos, cut = int(frame) / 100, int(cutoff)
    mode = 'Poly'
    if bass or lead:
        mode = 'Legato' if shape in ('slide','hold','call','cry','reed','boom') else 'Mono'
    p = dict(wt_table=TABLES[int(table)], wt_morph=pos, wt_level=.91, wt_drift=.018 if bass else .08 + .16*mod,
             wt_pw=.5, voice_mode=mode, glide={'slide': 126, 'cry': 245, 'boom': 190}.get(shape, 57) if mode == 'Legato' else 0,
             amp_a=a, amp_d=d, amp_s=s, amp_r=r, flt_a_cut=cut, flt_a_res=res, flt_drive=.16 if long else .255,
             flt_key=.34 if bass else .55, flt_env=env, fenv_a=fa, fenv_d=fd, fenv_s=fs, fenv_r=r,
             vel_amp=.72 if struck else .57, v2_organic_amt=.035 if bass else (.26 if long else .09),
             verb_mix=mix, verb_decay=decay, verb_size=size, verb_pre=pre, verb_damp=damp, verb_mod=mod,
             verb_low=340 if bass else 180+100*damp, mono_freq=240 if bass else 205, clip_ceiling=-1.8, v2_peak_guard="On",
             ott_on='On', ott_depth=.085 if bass else .04, ott_up=0, ott_down=.55, ott_time=1.4,
             ott_low=0 if bass or role in ('Drone','Impact') else -5.5, ott_lox=115, ott_hix=2800,
             ott_high=-1.7 if style=='Witch' else -.5, out_gain=0,
             tube_on='On', tube_drive=.34, tube_mix=.0, tube_out=-10, tube_bias=.16,
             fm_on='On', fm_ratio='2', fm_key=.26, fm_index=0, fm_env=0, fm_decay=.32,
             v2_bbd_mode='Mode I', v2_bbd_mix=0, v2_bbd_depth=.48, v2_bbd_rate=.39)
    if bass or role == 'Impact':
        p.update(sub_on='On', sub1_oct='0' if bass else '-1', sub1_level=.47 if bass else .32,
                 sub1_shape=.045, sub_weight=.13, sub_tone=.16, sub_send=.025, wt_level=.77)
    # Timbre on the second macro, with a matching two-dimensional playing surface.
    if layer in FM:
        ratio, idx, hit, sec, fb, cents = FM[layer]
        p.update(fm_ratio=ratio, fm_index=idx, fm_env=hit, fm_decay=sec, fm_feedback=fb, fm_fine=cents)
        character = (layer.upper(), dict(fm_index=idx+.195, fm_env=hit+.13))
    elif layer in MODES:
        wet, ring, bright, stiff, strike, hit = MODES[layer]
        p.update(res_on='On', res_model=layer, res_decay=ring, res_mix=wet, res_stiff=stiff,
                 res_bright=bright, res_pos=strike, res_strike=hit, res_input=.49,
                 res_damper=.75 if struck else .33)
        character = ('RING', dict(res_bright=.96, res_mix=.78, res_decay=ring*1.65, res_pos=.045))
    elif layer in GRAINS:
        length, density, pitch, rev, spray, wet, chance = GRAINS[layer]
        p.update(gran_on='On', gran_size=length, gran_density=density, gran_pitch=pitch, gran_reverse=rev,
                 gran_spray=spray, gran_mix=wet, gran_chance=chance, gran_div='1/8T' if rev>.5 else '1/16')
        character = (layer.upper(), dict(gran_mix=.74, gran_size=length*.61, gran_spray=.93))
    elif layer in VOWELS:
        vowel, shift, body = VOWELS[layer]
        p.update(form_on='On', form_mix=.72, form_vowel=vowel, form_body=body, form_shift=shift, form_res=.48)
        character = ('VOWEL', dict(form_vowel=3.88 if vowel<2 else .25, form_mix=.92, form_shift=shift+3))
    elif layer in ('floor','ember','choirlow'):
        p.update(drone_on='On', drone_level=.31, drone_oct={'floor':'-2','ember':'-1','choirlow':'0'}[layer],
                 drone_attack=a*.001+.32, drone_release=r*.001+1.15, drone_motion=.66, drone_spread=.57,
                 drone_tone=.18 if layer=='floor' else .57)
        character = ('DRONE', dict(drone_tone=.95, drone_level=.59, drone_spread=.94))
    elif layer in ('root','octave','growl','rumble'):
        depth, wt, tone, weight, sh = {'root':(.79,.31,.05,.04,0), 'octave':(.61,.58,.33,.2,.16),
                                       'growl':(.68,.66,.61,.46,.7), 'rumble':(.87,.45,.19,.32,.1)}[layer]
        p.update(sub_on='On', sub1_oct='0', sub1_level=depth, sub1_shape=sh, sub_tone=tone, sub_weight=weight,
                 wt_level=wt, wt_oct='+1' if layer=='octave' else '0', sub2_level=.23 if layer=='rumble' else 0)
        character = ('PRESENCE', dict(sub_tone=.98, sub1_shape=.95, wt_pw=.27))
    elif layer in ('pluck','wood','skin'):
        p.update(v2_lpg_mode={'pluck':'Both', 'wood':'LPF','skin':'VCA'}[layer], v2_lpg_strike=.87,
                 v2_lpg_decay=.28 if layer=='pluck' else .54, v2_tex_mode='Metal Exciter', v2_tex_mix=.075)
        character = ('STRIKE', dict(v2_lpg_decay=.86, v2_tex_mix=.36, fm_env=.38))
    else:
        raise ValueError(layer)

    if colour in ('heat','burn','tear','fuzz'):
        typ, drive, blend, trim = {'heat':('Triode',.38,.42,-9), 'burn':('Pentode',.52,.6,-13),
                                   'tear':('Starved',.51,.36,-9), 'fuzz':('Triode',.69,.69,-13)}[colour]
        p.update(tube_mode=typ, tube_drive=drive, tube_mix=blend, tube_out=trim, v2_rail_sag=.28)
    elif colour in ('choir','wide','slow'):
        typ, amount, hz, depth = {'choir':('Ensemble',.51,.74,.7), 'wide':('Mode II',.4,.43,.46),
                                  'slow':('Mode I',.36,.18,.79)}[colour]
        p.update(v2_bbd_mode=typ, v2_bbd_mix=amount, v2_bbd_rate=hz, v2_bbd_depth=depth)
    elif colour in ('film','worn','warp'):
        wow, flutter, age = {'film':(.067,.031,.18),'worn':(.13,.078,.39),'warp':(.25,.12,.29)}[colour]
        p.update(vhs_on='On',vhs_wow=wow,vhs_flutter=flutter,vhs_age=age,vhs_drift=wow*.54,vhs_rate=.39,
                 bias_on='On',bias_amount=.08,bias_sat=.24,bias_sag=.19)
    elif colour in ('bits','rust','radio'):
        bits, rate, wet = {'bits':(7,10900,.31), 'rust':(9,5300,.46), 'radio':(6,7800,.24)}[colour]
        p.update(crush_on='On', crush_bits=bits, crush_rate=rate, crush_pre=.48, crush_post=.62, crush_mix=wet,
                 v2_out_cut=6850 if colour=='radio' else 12400)
    elif colour in ('parallel','narrow','snake'):
        p.update(flt_route='Serial' if colour=='narrow' else 'Parallel',
                 flt_b_cut=cut*(.66 if colour=='snake' else 1.64), flt_b_res=.56 if colour=='snake' else .31,
                 v2_fb_filter=-.28 if colour=='narrow' else .27, v2_fb_fm=.27 if colour=='snake' else 0)
    elif colour in ('tape','sag','iron'):
        p.update(bias_on='On', bias_sat=.44 if colour=='iron' else .235, bias_sag=.66 if colour=='sag' else .23,
                 bias_amount=-.17, v2_rail_sag=.64 if colour=='sag' else .19, v2_rail_time=64)
    elif colour in ('hiss','breath','steel'):
        p.update(v2_tex_mode='Metal Exciter' if colour=='steel' else 'Tape Air',v2_tex_mix=.21 if colour=='steel' else .12,
                 v2_tex_tone=.68 if colour=='breath' else .39, v2_tex_drive=.48)
        if colour=='hiss': p.update(noise_on='On', noise_hiss=.056, noise_crackle=.08, noise_dyn=1)
    elif colour in ('smear','bounce'):
        p.update(v2_disp_stages='8 Stg' if colour=='smear' else '5 Stg', v2_disp_freq=92 if colour=='bounce' else 360,
                 v2_disp_pinch=.76, envf_on='On', envf_cut=1100, envf_depth=.52, envf_res=.3, envf_mix=.49)
    elif colour in ('tank','pipe','stairs'):
        p.update(conv_on='On', conv_ir={'tank':'Water Tank','pipe':'Concrete Pipe','stairs':'Stairwell'}[colour],
                 conv_size=.78 if colour=='pipe' else 1.1, conv_mix=.235)
    elif colour == 'pulse':
        p.update(wt_pw=.36,wt_pwm=.38,wt_pwm_rate=.54)
    else:
        raise ValueError(colour)

    rhythm = motion[0] in CLOCK and motion[1:2].isdigit()
    if rhythm:
        div = '1/' + motion[1:]
        hard = motion[0] in 'pqgr'
        first = lfo(CLOCK[motion[0]], div=div, to=dict(wt_level=p['wt_level']*.23 if hard else p['wt_level']*.71,
                    flt_a_cut=cut*(.38 if hard else 1.91)), uni=hard, smooth=.075, warp=-.17 if hard else .19, mode='Retrig')
        second = lfo('Triangle', div='1/4D' if div!='1/4D' else '1/8T', to=dict(wt_morph='+.14'), phase=.28)
    elif motion in ('drop','hit','dive','lift'):
        speed, interval = {'hit':(17,7),'drop':(6,12),'dive':(.39,12),'lift':(.81,-7)}[motion]
        first = lfo('Ramp Down', hz=speed, to=dict(wt_semi=interval), mode='One-shot', uni=True, warp=-.27)
        second = lfo('Wander', hz=.42, to=dict(wt_morph='+.087'))
    else:
        freq, depth, curve = {'float':(.073,.19,'Sine'), 'wind':(.21,.22,'Wander'), 'fold':(.32,.27,'Triangle'),
            'sway':(.135,.125,'Sine'), 'slow':(.041,.31,'Triangle'), 'dust':(.63,.115,'S&H'),
            'flick':(2.4,.14,'Wander'), 'wave':(.48,.09,'Sine'), 'roll':(.88,.25,'Triangle')}[motion]
        first = lfo(curve, hz=freq, to=dict(wt_morph='+'+str(depth), flt_a_cut=cut*(1.14+depth)),
                    smooth=.29 if curve=='S&H' else .035, phase=pos*.4, warp=pos-.46)
        second = lfo('Sine', hz=freq*.61, to=dict(wt_pw='+.038' if bass else '+.084'), phase=.38)
    # Recorded attacks can lose 40 dB across a table. Keep automatic
    # movement inside the playable frames, leaving the full range on X.
    if 220 <= int(table) <= 276 or int(table) in (46, 123, 330, 353):
        for lane in (first, second):
            if 'wt_morph' in lane['to']:
                lane['to']['wt_morph'] = '+.025' if pos < .1 else '+.057'
    if layer in VOWELS:
        second['to']['form_vowel'] = '+.61' if p['form_vowel'] < 3 else '-.83'
    if layer in GRAINS:
        second['to']['gran_size'] = 'x1.22'
    third = lfo('Sine', hz=4.6+pos, to=dict(wt_fine='+6' if lead else '+1.7'), fade=.46, mode='Retrig')
    if role == 'Pulse':
        third = lfo('Stairs', div='1 bar', to=dict(wt_pw='+.19', flt_a_res='+.21'), warp=.35, smooth=.06)

    # Macros are in DSL author order. The panel keeps the same performance order across categories.
    width = ('STACK', dict(v2_bbd_mix=.86, v2_bbd_depth=.95, wt_pwm=.29, wt_pwm_rate=1.3))
    if bass or role=='Impact':
        width = ('FLOOR', dict(sub1_level=.78, sub_tone=.85, sub_weight=.50, flt_a_cut=cut*.59))
    shape_knob = ('LINGER', dict(amp_r=min(6200, r*3.4), amp_d=min(8700, d*1.55), amp_s=.29, fenv_d=fd*2.2))
    if s>.49 or long:
        shape_knob = ('SHORT', dict(amp_a=2 if a>12 else 75, amp_s=.42, amp_d=1350, amp_r=220, fenv_s=.09))
    colour_knob = ('SHADOW', dict(v2_out_cut=620 if bass else 1750, post_tilt=-4, flt_a_res=.53))
    if colour in ('bits','rust','radio'):
        colour_knob = ('PIXELS', dict(crush_rate=1900,crush_mix=.86,crush_bits=4.5,crush_post=.81))
    if colour in ('film','worn','warp'):
        colour_knob = ('WEAR', dict(vhs_wow=.51,vhs_flutter=.29,vhs_age=.76,post_tilt=-5))
    if colour in ('parallel','narrow','snake'):
        colour_knob = ('TWIN', dict(flt_b_cut=335, flt_b_res=.69, v2_fb_fm=.43, wt_pw=.28))
    room_knob = ('DISTANCE', dict(verb_mix=.79, verb_decay=min(24,decay*2.65), verb_low=132, verb_damp=.32))
    drive = ('DRIVE', dict(tube_mix=.94,tube_drive=min(.92,p['tube_drive']+.26),flt_drive=.52,pre_tilt=3))
    motion_knob = ('RIPPLE', dict(wt_pwm=.64,wt_pwm_rate=3.9, flt_a_res=.49))
    if rhythm:
        motion_knob = ('PULSE', dict(lfo1_warp=.68, wt_pwm=.54, wt_pwm_rate=2.4, flt_a_res=.49))
    tone = ('OPEN', dict(flt_a_cut=min(16500,cut*3.6), flt_a_res=.47, ott_high=5))
    if cut>3200:
        tone = ('MUTE', dict(flt_a_cut=cut*.23, flt_a_res=.28,ott_high=-6))
    macros = [tone, character, shape_knob, room_knob, motion_knob, drive, width, colour_knob]
    vel = dict(flt_a_cut=cut*1.65, fm_env=p['fm_env']+.15)
    mw = dict(wt_pw=.21 if p['wt_pw']>.4 else .69, flt_a_cut=cut*1.95)
    at = dict(fm_index=p['fm_index']+.175, flt_a_res=.54)
    if layer in VOWELS:
        mw = dict(form_vowel=.15 if p['form_vowel']>2 else 3.8, wt_pw=.28)
    if layer in MODES:
        vel = dict(res_bright=.92, flt_a_cut=cut*2.15)
    if lead:
        mw = dict(wt_pw=.225, flt_a_cut=cut*2.24)
    xy = (('FRAME',dict(wt_morph=.94 if pos<.5 else .06,wt_pw=.68)),('HALO',dict(verb_mix=.68,flt_a_cut=cut*2)))
    # Performance edits after short-note, chord and pressure auditions.
    if name in ('Candle Wax', 'Night Swim', 'Slow Venom'):
        tone[1].update(sub_tone=.86, wt_pw=.27)
    if name in ('Blank Tape', 'Noon Bell', 'Oxbow', 'Rift Bell'):
        tone[1].update(fm_index=.27, wt_pw=.32)
    if name in ('Air Pocket', 'Deep Scan', 'Night Swim', 'Out of Phase'):
        character[1].update(wt_pw=.17, fm_index=.25)
    if name in ('Ash Circuit', 'Blade Choir', 'Loose Panel', 'Phase Key', 'Slow Venom',
                'Small Error', 'Stone Fruit', 'Tuned Rain', 'Toy Assembly'):
        motion_knob[1].update(wt_pw=.22, fm_env=.41)
        if layer in MODES:
            motion_knob[1].pop('wt_pw')
            motion_knob[1].pop('fm_env')
            motion_knob[1].update(res_pos=.063, res_bright=.86)
    if name in ('Clock Salt', 'Glass Jaw', 'Hard Reset', 'Null Chapel', 'Puppet Wire',
                'Slow Venom', 'Two Graves', 'Wintering'):
        drive[1].update(fm_feedback=.49, fm_index=.29)
        if bass: drive[1].pop('pre_tilt')
        if bass: drive[1].update(sub1_shape=.91)
    if name in ('Tuned Rain', 'Basalt Keys', 'Loose Panel', 'Small Magnet', 'Pressure Hull'):
        at = dict(res_mix=.81, res_bright=.96)
    if name == 'Pressure Hull':
        motion_knob[1].update(res_pos=.054, res_mix=.73)
    if name == 'Loose Panel':
        mw = dict(res_pos=.42, res_mix=.78)
    if name == 'Night Census':
        first['to']['wt_morph'] = '+.063'
        second['to']['form_vowel'] = '+.32'
    if name == 'Deep Scan':
        p.update(wt_oct='-1', v2_out_cut=1270, v2_out_res=.35, sub1_level=.16)
    if name == 'Rail Drop':
        p.update(res_stiff=.78, res_pos=.31, res_decay=1.84, res_bright=.36, res_mix=.57,
                 sub1_level=.19, wt_oct='+1', post_tilt=-3)
    if name in ('Mirror Room', 'Silver Tooth', 'Black Salt', 'Home Computer', 'Head Count'):
        drive[1].update(fm_feedback=.51, fm_index=.32)
    if name in ('Wintering','Glass Jaw','Clock Salt','Mirror Room','Silver Tooth','Black Salt','Home Computer','Head Count'):
        drive[1].pop('pre_tilt')
    if name in ('Wet Contact','Blood Moon'):
        character[1].update(form_mix=.8, form_shift=p['form_shift']+1.6)
    if name == 'Violet Static':
        character[1].update(form_mix=.54, form_vowel=1.83)
    if name == 'Mirror Room':
        character[1].update(fm_index=.143, fm_env=.23)
    if name in ('Spirit Box','Puppet Wire','Bit Garden','Drop Frame','Clock Salt','Home Computer'):
        colour_knob[1].update(crush_mix=.61, crush_post=.64)
    if name in ('Bruise Blue','Fixed Point','Neon Scar'):
        colour_knob[1].update(flt_b_cut=890, flt_b_res=.56)
    if name == 'Loose Change':
        colour_knob[1].update(v2_out_cut=2750)
    if shape == 'pin':
        shape_knob[1].update(amp_s=.045)
    # Last pass on the sound at rest. Keep performance targets independent
    # of the starting position. The second clock can cross the main pattern.
    for field in settings.split():
        key, value = field.split('=', 1)
        if key == 'clock':
            if not rhythm:
                raise ValueError(f'{name} has no main clock')
            second['div'] = value
        elif SPECS[key].type == 'Float':
            p[key] = float(value)
        else:
            p[key] = value.replace('_', ' ')
    if name == 'Grain Elevator':
        character[1].update(gran_mix=.89, gran_chance=.82)
    if name == 'Noon Bell':
        tone[1].pop("fm_index")
        tone[1].update(res_bright=.28, res_pos=.43)
        at = dict(res_mix=.71, res_stiff=.32)
    if name == 'Pressure Hull':
        mw = dict(res_pos=.39, res_bright=.8)
    if name == 'Static Charge':
        motion_knob[1].update(gran_mix=.57)
    if name in ('Ship Breaker', 'Purple Motor'):
        motion_knob[1].update(sub1_shape=.91, fm_env=.42)
    if name == 'Bruise Blue':
        tone[1].update(fm_index=.32, flt_b_cut=3650)
    if name == 'Hard Reset':
        drive[1].pop('pre_tilt', None)
        drive[1].pop('fm_feedback', None)
    if name == "Carbon Copy":
        colour_knob[1].update(crush_mix=.57, crush_post=.59)
        drive[1].pop("pre_tilt", None)
        drive[1].update(form_shift=2.1)
    if name == 'Patch Cable':
        drive[1].update(fm_index=.31)
    if name == 'Stone Fruit':
        tone[1].update(res_pos=.051, res_bright=.79)
        at = dict(res_mix=.84, flt_a_cut=2900)
    # A contour can already sit at a shared macro endpoint. Exclude such no-ops.
    for label, route in macros:
        for key, target in list(route.items()):
            if abs(SPECS[key].norm(p.get(key, SPECS[key].df))-SPECS[key].norm(target)) < .006:
                del route[key]
    tags = '|'.join(dict.fromkeys((layer.title(), colour.title(), STYLE[style], 'Sync' if rhythm else shape.title())))
    preset(name, category, tags, desc, macros, vel, mw, at, xy, first, second, third, **p)


def load():
    for line in Path(HERE, 'score.txt').read_text().splitlines():
        if not line or line.startswith('#'): continue
        if line.startswith('['):
            category = line[1:-1]
        else:
            name, recipe, settings, desc = line.split('|')
            voice(name, category, recipe, settings, desc)

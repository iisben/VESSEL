"""Fifty cinematic presets: pads, keys, plucks, basses, leads, drones and impacts for score work."""
from dsl import preset, lfo


def eq(lo=-6, lox=110, mid=0, hi=0, hix=2600, glue=0, out=0):
    """The multiband's crossover as a three-band EQ; glue adds a little of its compression."""
    return dict(ott_on='On', ott_depth=glue, ott_up=0, ott_down=.6, ott_time=1.5, ott_low=lo, ott_lox=lox, ott_mid=mid, ott_high=hi, ott_hix=hix, ott_out=out)


def chorus(mode='Ensemble', mix=.4, rate=.5, depth=.5, tone=9000): return dict(v2_bbd_mode=mode, v2_bbd_mix=mix, v2_bbd_rate=rate, v2_bbd_depth=depth, v2_bbd_tone=tone)


def hall(mix=.2, decay=4, size=.7, pre=25, low=240, damp=.45, mod=.35): return dict(verb_mix=mix, verb_decay=decay, verb_size=size, verb_pre=pre, verb_low=low, verb_damp=damp, verb_mod=mod)


def amp(a, d, s, r): return dict(amp_a=a, amp_d=d, amp_s=s, amp_r=r)


def fenv(a, d, s, r, amt): return dict(fenv_a=a, fenv_d=d, fenv_s=s, fenv_r=r, flt_env=amt)


def tape(wow=0, flutter=0, drift=0, age=0, rate=4): return dict(vhs_on='On', vhs_wow=wow, vhs_flutter=flutter, vhs_drift=drift, vhs_age=age, vhs_rate=rate)


def drive(d=.5, mix=0, out=-14, bias=.1, mode='Triode'): return dict(tube_on='On', tube_mode=mode, tube_drive=d, tube_mix=mix, tube_bias=bias, tube_out=out)


def wide(t=11, w=0, x=400): return dict(haas_on='On', haas_time=t, haas_width=w, haas_xover=x)


def sub(l1=0, o1='-1', s1=0, l2=0, o2='-2', s2=0): return dict(sub_on='On', sub1_level=l1, sub1_oct=o1, sub1_shape=s1, sub2_level=l2, sub2_oct=o2, sub2_shape=s2)


def fm(ratio, idx, env=0, decay=.4, fb=0, key=.3, fine=0): return dict(fm_on='On', fm_ratio=ratio, fm_index=idx, fm_env=env, fm_decay=decay, fm_feedback=fb, fm_key=key, fm_fine=fine)


def res(model, mix, decay=2, bright=.5, strike=.5, inp=.3, damper=.5, stiff=.1, pos=.18, tune=0):
    return dict(res_on='On', res_model=model, res_mix=mix, res_decay=decay, res_bright=bright, res_strike=strike, res_input=inp, res_damper=damper, res_stiff=stiff, res_pos=pos, res_tune=tune)


def vib(hz=5.2, cents=7, fade=.7): return lfo('Sine', hz=hz, to=dict(wt_fine=f'+{cents}'), mode='Retrig', fade=fade)


# ================================================================================================= PADS
C = 'Cine Pad'

preset('Cathedral Dawn', C, 'Cinematic|Warm|Hopeful|Strings', 'A warm analogue string section waking up under stained glass. Plays full chords without crowding a mix; lean on aftertouch to let the light in.',
    wt_morph=.27, wt_pwm=.22, wt_pwm_rate=.28, wt_drift=.45, wt_level=.8, **sub(0, '-1', 0), form_on='On', form_body=.7, form_mix=.3, form_vowel=2, form_res=.25, **amp(420, 900, .85, 1100),
    flt_a_cut=1500, flt_a_res=.08, flt_key=.5, flt_drive=.15, **fenv(700, 1800, .55, 1200, .16), **chorus('Ensemble', .42, .45, .5), **hall(.19, 4.2), **eq(-7, 120, -.5, 2.5, 2600), **drive(.5), **wide(),
    lfo1=lfo('Wander', hz=.13, to=dict(flt_a_cut='x1.3', wt_morph='+.02')), lfo2=lfo('Sine', hz=.07, to=dict(wt_pwm='+.12')),
    vel=dict(flt_a_cut='x1.7', amp_a='x.45'), mw=dict(v2_bbd_mix=.75, flt_a_cut='x1.5'), at=dict(flt_a_cut='x2.2', wt_level='+.06'),
    xy=(('LIGHT', dict(flt_a_cut='x2')), ('SPACE', dict(verb_mix=.3))),
    macros=[('LIGHT', dict(flt_a_cut=6500)), ('REEDS', dict(wt_pwm=.9, wt_morph=.5, form_mix=.55, form_vowel=1)), ('SWELL', dict(amp_a=2200, amp_r=3200, fenv_a=2400)), ('NAVE', dict(verb_mix=.4, verb_decay=8)),
            ('DRIFT', dict(wt_drift=.9, v2_bbd_rate=2.2, v2_bbd_depth=1, v2_bbd_mix=.65, wt_pwm=.5)), ('VALVE', dict(tube_mix=.8, flt_drive=.45, flt_a_cut='x1.2')), ('BODY', dict(sub1_level=.28, ott_low=-4)), ('WIDTH', dict(haas_width=.65, v2_bbd_mix=.7, ott_high='+4.5'))])

preset('Glass Horizon', C, 'Cinematic|Glassy|Cold|Wide', 'Clear frequency-modulated glass with a slow tide inside it. Sits high and open above low strings; the mod wheel makes it ring.',
    wt_table='Basics - Sine to Saw', wt_morph=.18, wt_drift=.4, wt_level=.85, wt_pwm=.12, wt_pwm_rate=.17, **fm('2', .2, .16, 2.5, 0, .5), **amp(650, 1200, .8, 1800),
    flt_a_cut=3800, flt_a_res=.05, flt_key=.35, **chorus('Mode I', .45, .4, .5), **hall(.22, 5.5, .8, 35, 320, .35), **eq(-9, 130, -1, 1.5, 2600), **wide(),
    lfo1=lfo('Sine', hz=.09, to=dict(fm_index='+.07')), lfo2=lfo('Wander', hz=.2, to=dict(wt_morph='+.08', flt_a_cut='x1.25')),
    vel=dict(fm_index='+.1', amp_a='x.4'), mw=dict(fm_index='+.16', v2_bbd_depth=.9), at=dict(fm_index='+.14', flt_a_cut='x1.6'),
    xy=(('GLASS', dict(fm_index='+.1')), ('SPACE', dict(verb_mix=.34))),
    macros=[('CLARITY', dict(flt_a_cut=9000, ott_high=4)), ('RING', dict(fm_index=.42)), ('BLOOM', dict(amp_a=2600, amp_r=4500)), ('VOID', dict(verb_mix=.42, verb_decay=10)),
            ('TIDE', dict(wt_pwm=.6, v2_bbd_rate=1.2)), ('DETUNE', dict(wt_drift=1, fm_fine=9)), ('DARKEN', dict(flt_a_cut=900)), ('WIDTH', dict(haas_width=.7, v2_bbd_mix=.75, ott_high='+4.5'))])

preset('Silver Nitrate', C, 'Cinematic|Noir|Nostalgic|Soft', 'Soft mono-era string machine remembered through old film stock. Close, dusty and tender; made for two-note harmony under dialogue.',
    wt_table='Basics - Square Sine', wt_morph=.35, wt_pwm=.35, wt_pwm_rate=.4, wt_drift=.35, wt_level=.85, **amp(260, 700, .8, 800),
    flt_a_cut=1900, flt_a_res=.12, flt_key=.6, **fenv(350, 1400, .5, 900, .1), **chorus('Mode II', .4, .6, .5, 7000), **tape(.12, .1, .25, .22, .7), **hall(.16, 2.6, .5, 15, 260, .6), **eq(-6, 140, 0, -1, 2600), **drive(.5, .35),
    noise_on='On', noise_hiss=.07, noise_tone=.45, noise_dyn=.9,
    lfo1=lfo('Triangle', hz=.16, to=dict(flt_a_cut='x1.3')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(vhs_wow=.4, flt_a_cut='x1.7'), at=dict(flt_a_cut='x1.9', wt_pwm=.6),
    xy=(('FOCUS', dict(flt_a_cut='x2')), ('AGE', dict(vhs_age=.45, vhs_wow='+.12'))),
    macros=[('FOCUS', dict(flt_a_cut=5200)), ('REED', dict(wt_morph=.85, wt_pwm=.7)), ('FADE', dict(amp_a=1500, amp_r=2600)), ('ROOM', dict(verb_mix=.34, verb_decay=5)),
            ('REEL', dict(vhs_wow=.55, vhs_drift=.7, lfo1_rate=.6, wt_pwm_rate=1.4)), ('VALVE', dict(tube_mix=.9)), ('DUST', dict(noise_hiss=.2, vhs_age=.55)), ('WIDTH', dict(v2_bbd_mix=.8, wt_drift=.8, ott_high='+4.5'))])

preset('Slow Continent', C, 'Cinematic|Epic|Evolving|Wide', 'A landmass of detuned saws that never stops moving. Two notes fill a cinema; four notes move it.',
    wt_table='Basics - Saw Morph 01', wt_morph=.55, wt_pwm=.3, wt_pwm_rate=.12, wt_drift=.7, wt_level=.8, **sub(0, '0', 0, .1, '-1', .1), **amp(900, 1500, .85, 1900),
    flt_a_cut=1050, flt_a_res=.14, flt_key=.45, flt_drive=.2, **fenv(1800, 3000, .6, 2000, .2), **chorus('Ensemble', .35, .3, .55), **hall(.18, 5, .8, 30, 260), **eq(-5, 100, -.5, 3, 2600, .12), **drive(.5, .3), **wide(13),
    lfo1=lfo('Sine', hz=.06, to=dict(wt_morph='+.22', flt_a_cut='x1.35')), lfo2=lfo('Wander', hz=.23, to=dict(flt_a_cut='x1.15', wt_pwm='+.15')),
    vel=dict(flt_a_cut='x1.6', amp_a='x.5'), mw=dict(wt_morph=.15, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2.4', tube_mix=.6),
    xy=(('RISE', dict(flt_a_cut='x2.2')), ('SPACE', dict(verb_mix=.3))),
    macros=[('RISE', dict(flt_a_cut=5200)), ('STRATA', dict(wt_morph=.05, wt_pwm=.6)), ('TIMESCALE', dict(amp_a=4000, amp_r=5000, fenv_a=5000)), ('SKY', dict(verb_mix=.38, verb_decay=9)),
            ('PLATES', dict(wt_pwm=.8, wt_pwm_rate=.4)), ('MAGMA', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.35')), ('BEDROCK', dict(sub2_level=.5, ott_low=-1)), ('WIDTH', dict(haas_width=.7, wt_drift=1, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Frost Choir', C, 'Cinematic|Vocal|Airy|Cold', 'A distant wordless choir in cold air. Vowels drift by themselves; velocity brings the singers closer.',
    wt_table='Vocal - Voxus', wt_morph=.2, wt_drift=.55, wt_level=.85, wt_pwm=.1, wt_pwm_rate=.31, **amp(480, 900, .85, 1500),
    flt_a_cut=3200, flt_a_res=.06, flt_key=.3, **fenv(600, 1500, .7, 1500, .08), **chorus('Ensemble', .45, .5, .45), **hall(.24, 5, .75, 40, 300, .4), **eq(-9, 140, -.5, 2, 2600), **wide(),
    noise_on='On', noise_hiss=.11, noise_tone=.75, noise_dyn=1, form_on='On', form_vowel=.6, form_mix=0, form_res=.35,
    lfo1=lfo('Wander', hz=.16, to=dict(wt_morph='+.12', form_vowel='+.5')), lfo2=vib(5.1, 5, 1.2),
    vel=dict(flt_a_cut='x2', amp_a='x.5'), mw=dict(form_mix=.3, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', wt_morph='+.2'),
    xy=(('VOWEL', dict(form_vowel='+1.2', wt_morph='+.15')), ('SPACE', dict(verb_mix=.36))),
    macros=[('BREATH', dict(noise_hiss=.3, flt_a_cut=5500)), ('VOWEL', dict(wt_morph=.75)), ('SWELL', dict(amp_a=2400, amp_r=3500)), ('CHAPEL', dict(verb_mix=.44, verb_decay=9)),
            ('SINGERS', dict(wt_drift=1, v2_bbd_mix=.75, wt_pwm=.45, lfo1_rate=.45)), ('THROAT', dict(form_mix=.4, form_res=.5)), ('SHADOW', dict(flt_a_cut=800)), ('WIDTH', dict(haas_width=.7, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Weightless', C, 'Cinematic|Ambient|Pure|Floating', 'Almost nothing: a pure tone with glass bowls resonating in sympathy. For space, sleep and the moment after impact.',
    wt_table='Digital - Chill Sines', wt_morph=.42, wt_drift=.5, wt_level=.85, flt_drive=.2, **sub(0, '-1', 0), **amp(900, 1500, .85, 2600),
    flt_a_cut=4000, flt_a_res=.02, flt_key=.2, vel_amp=.5, **res('Bowl', .3, 6, .35, .12, .35, .15), **chorus('Mode I', .24, .35, .35), **hall(.25, 7, .85, 45, 300, .35), **eq(-4, 100, 0, 2, 2600), **wide(),
    lfo1=lfo('Sine', hz=.08, to=dict(wt_morph='+.15')), lfo2=lfo('Wander', hz=.18, to=dict(wt_level='-.05', res_mix='+.06')),
    vel=dict(wt_morph='-.25', res_strike='+.25'), mw=dict(res_mix=.45, v2_bbd_depth=1), at=dict(wt_morph='-.35', flt_a_cut='x1.6'),
    xy=(('HALO', dict(res_mix='+.2')), ('SPACE', dict(verb_mix=.38))),
    macros=[('OVERTONE', dict(wt_morph=.2)), ('BOWLS', dict(res_mix=.58, res_bright=.6)), ('FLOAT', dict(amp_a=3500, amp_r=6000)), ('VACUUM', dict(verb_mix=.45, verb_decay=14)),
            ('ORBIT', dict(v2_bbd_rate=2.2, wt_drift=.95, v2_bbd_mix=.75)), ('STRIKE', dict(res_strike=.75, amp_a=120)), ('GRAVITY', dict(sub1_level=.28, ott_low=-1)), ('WIDTH', dict(haas_width=.8, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Long Burn', C, 'Cinematic|Organ|Tense|Building', 'Reed-organ harmonics under slow pressure. Holds tension for minutes and opens, on the wheel, into full light.',
    wt_table='Instruments - Organ 01', wt_morph=.2, wt_pwm=.15, wt_pwm_rate=.5, wt_drift=.35, wt_level=.8, **sub(0, '-1', 0), **amp(180, 600, .9, 900),
    flt_a_cut=1700, flt_a_res=.1, flt_key=.5, flt_drive=.2, **chorus('Mode II', .4, 1.1, .4), **hall(.2, 5, .8, 20, 240, .4), **eq(-5, 100, -1, 1, 2600), **drive(.5, .3), **wide(),
    lfo1=lfo('Wander', hz=.12, to=dict(wt_morph='+.08', flt_a_cut='x1.2')), lfo2=lfo('Sine', hz=5.4, to=dict(wt_level='+.04'), smooth=.2),
    vel=dict(flt_a_cut='x1.6', amp_a='x.4'), mw=dict(flt_a_cut='x2.6', v2_bbd_rate=4.5), at=dict(tube_mix=.8, flt_a_cut='x2'),
    xy=(('STOPS', dict(wt_morph='+.12')), ('SPACE', dict(verb_mix=.34))),
    macros=[('OPEN', dict(flt_a_cut=6500)), ('STOPS', dict(wt_morph=.42)), ('SWELL', dict(amp_a=1800, amp_r=2400)), ('NAVE', dict(verb_mix=.4, verb_decay=10)),
            ('ROTOR', dict(v2_bbd_rate=6, v2_bbd_depth=.7)), ('FURNACE', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.5')), ('PEDAL', dict(sub1_level=.3)), ('WIDTH', dict(haas_width=.65, v2_bbd_mix=.7, ott_high='+4.5'))])

preset('Bowed Steel', C, 'Cinematic|Strings|Intimate|Bowed', 'A small bowed section with rosin still on the strings. Velocity sets the bow pressure, aftertouch leans into it.',
    wt_table='Instruments - ST Cello Solo', wt_morph=.4, wt_pwm=.12, wt_pwm_rate=.6, wt_drift=.5, wt_level=.85, **amp(240, 700, .85, 650),
    flt_a_cut=2600, flt_a_res=.1, flt_key=.45, **fenv(260, 900, .6, 700, .14), form_on='On', form_mix=.18, form_body=.6, form_vowel=1.4, form_res=.3, **chorus('Ensemble', .3, .55, .4), **hall(.18, 3.2, .6, 22, 260, .45), **eq(-5, 110, 0, 4, 2600), **wide(), **drive(.5, .25),
    lfo1=lfo('Wander', hz=.5, to=dict(wt_morph='+.14', flt_a_cut='x1.12')), lfo2=vib(5.4, 6, .6),
    vel=dict(flt_a_cut='x2', amp_a='x.3'), mw=dict(wt_morph=.85, vhs_wow=.25), at=dict(flt_a_cut='x1.9', tube_mix=.6), **tape(0, 0, .08, 0, 4),
    xy=(('BOW', dict(flt_a_cut='x1.9')), ('HALL', dict(verb_mix=.32))),
    macros=[('ROSIN', dict(flt_a_cut=5800, ott_high=8)), ('STRING', dict(wt_morph=.95)), ('LEGATO', dict(amp_a=900, amp_r=1800)), ('HALL', dict(verb_mix=.36, verb_decay=6)),
            ('SECTION', dict(wt_drift=1, v2_bbd_mix=.75, wt_pwm=.5)), ('GRIP', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.4')), ('BODY', dict(form_mix=.5, form_body=.9)), ('WIDTH', dict(haas_width=.65, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Violet Hour', C, 'Cinematic|Lush|Romantic|Analog', 'Pulse-width strings in their best light: thick, romantic, slightly unsteady. The pad you reach for when the scene finally breathes out.',
    wt_morph=.43, wt_pw=.2, wt_pwm=.28, wt_pwm_rate=.42, wt_drift=.5, wt_level=.75, **sub(0, '-1', 0), **amp(350, 900, .85, 1300),
    flt_a_cut=2600, flt_a_res=.12, flt_key=.5, flt_drive=.15, **fenv(600, 1500, .6, 1300, .14), **chorus('Ensemble', .4, .5, .5), **hall(.19, 4, .7, 25, 260), **eq(-7, 120, -2, 1, 2600), **drive(.5), **wide(),
    lfo1=lfo('Wander', hz=.17, to=dict(flt_a_cut='x1.25')), lfo2=lfo('Sine', hz=.05, to=dict(wt_pwm_rate='x1.8')),
    vel=dict(flt_a_cut='x1.7', amp_a='x.4'), mw=dict(wt_pwm_rate=2.2, flt_a_cut='x1.4'), at=dict(flt_a_cut='x2.2', v2_bbd_mix=.7),
    xy=(('GLOW', dict(flt_a_cut='x2')), ('SPACE', dict(verb_mix=.3))),
    macros=[('GLOW', dict(flt_a_cut=7000)), ('REEDS', dict(wt_morph=.24, wt_pwm=.7)), ('SWELL', dict(amp_a=2000, amp_r=3200)), ('DUSK', dict(verb_mix=.4, verb_decay=8)),
            ('SHIMMER', dict(wt_pwm_rate=3, wt_pwm=.7, v2_bbd_rate=2, v2_bbd_mix=.65)), ('VALVE', dict(tube_mix=.85)), ('BODY', dict(sub1_level=.32, ott_low=-4, flt_a_cut='x.7')), ('WIDTH', dict(haas_width=.7, wt_drift=.95, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Tidal', C, 'Cinematic|Rhythmic|Breathing|Evolving', 'Breathes with the song. A bar-long swell moves filter and timbre together, so one held chord becomes a phrase.',
    wt_table='Basics - Saw Morph 03', wt_morph=.4, wt_pwm=.25, wt_pwm_rate=.22, wt_drift=.5, wt_level=.8, **sub(0, '-1', 0), **amp(150, 800, .9, 1200),
    flt_a_cut=1350, flt_a_res=.22, flt_key=.45, flt_drive=.15, **chorus('Ensemble', .38, .4, .5), **hall(.2, 4.5, .7, 25, 260), **eq(-7, 120, -.5, 2.5, 2600), **drive(.5), **wide(),
    lfo1=lfo('Sine', div='1 bar', to=dict(flt_a_cut='x2', wt_level='+.1'), phase=.75), lfo2=lfo('Triangle', div='2 bar', to=dict(wt_morph='+.3')), lfo3=lfo('Wander', hz=.3, to=dict(wt_pwm='+.12')),
    vel=dict(flt_a_cut='x1.6', amp_a='x.4'), mw=dict(flt_a_res=.5, flt_a_cut='x1.5'), at=dict(flt_a_cut='x2', tube_mix=.6),
    xy=(('DEPTH', dict(flt_a_cut='x1.9')), ('SPACE', dict(verb_mix=.32))),
    macros=[('OPEN', dict(flt_a_cut=3600)), ('CURRENT', dict(wt_morph=.95, wt_pwm=.6)), ('EBB', dict(amp_a=1500, amp_r=3500)), ('DEEP', dict(verb_mix=.4, verb_decay=8)),
            ('EDGE', dict(flt_a_res=.58)), ('SALT', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.3')), ('UNDERTOW', dict(sub1_level=.28, ott_low=-4)), ('WIDTH', dict(haas_width=.7, v2_bbd_mix=.7, ott_high='+4.5'))])

preset('Cumulus', C, 'Cinematic|Airy|Breath|Soft', 'More air than tone. A soft cloud that lifts thin arrangements without ever asking for attention.',
    wt_table='Chill - Cloudy', wt_morph=.43, wt_drift=.6, wt_level=.85, vel_amp=.65, wt_pwm=.18, wt_pwm_rate=.2, **amp(340, 1000, .9, 1900),
    flt_a_cut=3800, flt_a_res=.05, flt_key=.3, **chorus('Ensemble', .45, .4, .5), **hall(.24, 5.5, .8, 35, 320, .35), **eq(-9, 140, 0, 1.5, 2600), **wide(),
    noise_on='On', noise_hiss=.15, noise_tone=.62, noise_dyn=1,
    lfo1=lfo('Wander', hz=.14, to=dict(wt_morph='+.02', flt_a_cut='x1.25')), lfo2=lfo('Wander', hz=.3, to=dict(noise_tone='+.15', noise_hiss='+.05')),
    vel=dict(wt_morph='-.08', flt_a_cut='x1.6'), mw=dict(noise_hiss='+.25', flt_a_cut='x1.8'), at=dict(flt_a_cut='x2', wt_morph='-.08'),
    xy=(('AIR', dict(noise_hiss='+.12')), ('SPACE', dict(verb_mix=.36))),
    macros=[('LIFT', dict(flt_a_cut=7500, ott_high=5)), ('VAPOUR', dict(wt_morph=.3, flt_a_cut='x1.5')), ('SWELL', dict(amp_a=2800, amp_r=4000)), ('SKY', dict(verb_mix=.42, verb_decay=10)),
            ('WIND', dict(noise_hiss=.5, noise_tone=.85)), ('RAIN', dict(flt_a_cut=900)), ('WARMTH', dict(wt_pwm=.55, ott_mid=2, ott_low=-4)), ('WIDTH', dict(haas_width=.75, wt_drift=1, ott_high='+4.5', v2_bbd_mix='+.3'))])

preset('Memory Reel', C, 'Cinematic|Nostalgic|Tape|Intimate', 'A home movie of a chord. Wow, worn highs and a narrow band keep it in the past tense until you open it up.',
    wt_table='Instruments - Keys Digital', wt_morph=.3, wt_drift=.4, wt_level=.85, wt_pwm=.15, wt_pwm_rate=.3, **amp(90, 1400, .6, 1100),
    flt_a_cut=2300, flt_a_res=.12, flt_key=.5, **fenv(40, 1500, .45, 1000, .12), **tape(.28, .18, .4, .4, .55), **chorus('Mode I', .35, .5, .5, 7000), **hall(.18, 3.2, .55, 18, 300, .6), **eq(-6, 160, .5, -1, 2600), **drive(.5, .4),
    noise_on='On', noise_hiss=.08, noise_crackle=.05, noise_tone=.4, noise_dyn=.85,
    lfo1=lfo('Wander', hz=.2, to=dict(flt_a_cut='x1.3', wt_morph='+.1')),
    vel=dict(flt_a_cut='x2', wt_morph='-.2'), mw=dict(vhs_wow=.6, flt_a_cut='x1.7'), at=dict(flt_a_cut='x1.9', tube_mix=.8),
    xy=(('FOCUS', dict(flt_a_cut='x2')), ('WEAR', dict(vhs_age=.65, vhs_wow='+.15'))),
    macros=[('FOCUS', dict(flt_a_cut=6500, vhs_age=.05)), ('COLOUR', dict(wt_morph=.75, flt_a_cut='x.8')), ('LINGER', dict(amp_s=.9, amp_r=3000)), ('ROOM', dict(verb_mix=.36, verb_decay=6)),
            ('WARP', dict(vhs_wow=.75, vhs_drift=.9, vhs_rate=2.2, lfo1_rate=.8, vhs_flutter=.5)), ('VALVE', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.4')), ('DUST', dict(noise_hiss=.2, noise_crackle=.25)), ('WIDTH', dict(v2_bbd_mix=.75, wt_drift=.9, ott_high='+4.5'))])

preset('Submerged', C, 'Cinematic|Dark|Muted|Underwater', 'Everything above the waterline removed. Slow resonant currents pass through the chord; aftertouch surfaces.',
    wt_table='Basics - Saw Squeeze', wt_morph=.25, wt_pwm=.2, wt_pwm_rate=.15, wt_drift=.5, wt_level=.85, **sub(0, '-1', 0), **amp(550, 900, .9, 1600),
    flt_a_cut=560, wt_fine=4, flt_a_res=.26, flt_key=.5, flt_drive=.2, **chorus('Ensemble', .4, .35, .55), **hall(.22, 5.5, .85, 30, 220, .55), **eq(-5, 100, -1, 4, 1600), **wide(), **drive(.5),
    lfo1=lfo('Sine', hz=.11, to=dict(flt_a_cut='x1.3')), lfo2=lfo('Wander', hz=.27, to=dict(flt_a_cut='x1.2', wt_morph='+.06')),
    vel=dict(flt_a_cut='x1.5', amp_a='x.5'), mw=dict(flt_a_res=.6, flt_a_cut='x1.6'), at=dict(flt_a_cut='x3.2', wt_morph='+.2'),
    xy=(('SURFACE', dict(flt_a_cut='x2.4')), ('DEPTH', dict(verb_mix=.34))),
    macros=[('SURFACE', dict(flt_a_cut=2800)), ('KELP', dict(wt_morph=.9, wt_pwm=.7, flt_a_cut='x1.2')), ('SINK', dict(amp_a=2200, amp_r=4000)), ('TRENCH', dict(verb_mix=.4, verb_decay=10)),
            ('SONAR', dict(flt_a_res=.66)), ('RUST', dict(tube_mix=.85)), ('PRESSURE', dict(sub1_level=.28, ott_low=-1)), ('WIDTH', dict(haas_width=.7, v2_bbd_mix=.7, ott_high='+4.5'))])

preset('Ascension', C, 'Cinematic|Rising|Bright|Triumphant', 'Hold the chord and it climbs: six seconds from a murmur to full brass and light. Retriggers with every new phrase.',
    wt_table='Basics - Saw Morph 02', wt_morph=.35, wt_pwm=.25, wt_pwm_rate=.3, wt_drift=.55, wt_level=.8, **sub(0, '-1', 0), **amp(120, 1200, .95, 1500),
    flt_a_cut=1600, flt_a_res=.12, flt_key=.45, flt_drive=.18, **chorus('Ensemble', .4, .5, .5), **hall(.2, 4.5, .75, 25, 280), **eq(-4.5, 120, 0, 2, 2600), **drive(.5), **wide(),
    lfo1=lfo('Saw', hz=.17, to=dict(flt_a_cut=4200, wt_morph='+.3'), mode='One-shot', uni=True), lfo2=lfo('Wander', hz=.25, to=dict(wt_pwm='+.12')), lfo3=vib(5, 5, 3),
    vel=dict(flt_a_cut='x1.5', amp_a='x.4'), mw=dict(flt_a_cut='x1.8', tube_mix=.5), at=dict(flt_a_cut='x1.7', wt_pwm=.6),
    xy=(('LIGHT', dict(flt_a_cut='x1.8')), ('SPACE', dict(verb_mix=.32))),
    macros=[('LIGHT', dict(flt_a_cut=3200)), ('BRASS', dict(wt_morph=.9)), ('CLIMB', dict(lfo1_rate=.8)), ('HEAVEN', dict(verb_mix=.4, verb_decay=9)),
            ('SHIMMER', dict(wt_pwm=.8, wt_pwm_rate=1.8)), ('VALVE', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.3')), ('BODY', dict(sub1_level=.28, ott_low=-3, flt_a_cut='x.85')), ('WIDTH', dict(haas_width=.7, wt_drift=.95, ott_high='+4.5', v2_bbd_mix='+.3'))])


# ================================================================================================= KEYS
C = 'Cine Keys'

preset('Felt Room', C, 'Cinematic|Piano|Intimate|Soft', 'A felted upright with the microphones inside the lid. Soft hammers, sympathetic strings, a little room. Plays quietly on purpose.',
    wt_table='Instruments - Keys Digital', wt_morph=.18, wt_drift=.2, wt_level=1, **amp(3, 2300, .0, 420), vel_amp=.7,
    flt_a_cut=700, flt_a_res=.03, flt_key=.55, **fenv(1, 620, .16, 400, .28), **res('String', .34, 3.2, .42, .42, .3, .55, .05, .14), **hall(.16, 2.4, .5, 14, 240, .5), **eq(-4, 100, 0, 1, 2200, .25, 4), **chorus('Mode I', 0, .4, .3), **drive(.6, .6, -10), **tape(0, 0, 0, 0, .8),
    noise_on='On', noise_hiss=0, noise_tone=.35, noise_dyn=1,
    lfo1=lfo('Wander', hz=.4, to=dict(wt_fine='+1.5')),
    vel=dict(flt_a_cut='x2.6', res_bright='+.2'), mw=dict(v2_bbd_mix=.5, vhs_wow=.2), at=dict(flt_a_cut='x1.8', res_mix=.55),
    xy=(('HAMMER', dict(flt_a_cut='x1.9')), ('ROOM', dict(verb_mix=.3))),
    macros=[('BRIGHT', dict(flt_a_cut=2000, res_bright=.7)), ('STRINGS', dict(res_mix=.65, res_strike=.45)), ('SUSTAIN', dict(amp_d=4200, amp_r=1800, res_damper=.1)), ('ROOM', dict(verb_mix=.34, verb_decay=5)),
            ('AGE', dict(vhs_wow=.4, vhs_drift=.5, v2_bbd_mix=.4)), ('DUST', dict(noise_hiss=.07, ott_high=3)), ('BODY', dict(ott_low=1, flt_a_cut='x.75')), ('CHORUS', dict(v2_bbd_mix=.65, ott_high=4))])

preset('Tine Memory', C, 'Cinematic|Electric Piano|Warm|Bell', 'Electric tines with a soft bark. Velocity walks from a lullaby to a bite; the wheel adds slow stereo tremble.',
    wt_morph=0, wt_drift=.25, wt_level=.85, **fm('14', .1, .22, .16, 0, .6), **amp(2, 2200, .12, 380), vel_amp=.65,
    flt_a_cut=3600, flt_a_res=.02, flt_key=.4, **chorus('Mode I', .28, .7, .45), **hall(.14, 2.6, .5, 16, 280), **eq(-4, 110, -.5, 2, 2600, .2, 2), **drive(.42, .3, -11), **wide(),
    lfo1=lfo('Sine', hz=4.6, to=dict(wt_level='-.05'), fade=.4, mode='Retrig'),
    vel=dict(fm_index='+.16', fm_env='+.16'), mw=dict(v2_bbd_depth=1, v2_bbd_rate=3.2), at=dict(tube_mix=.85, fm_index='+.08'),
    xy=(('BARK', dict(tube_mix=.75, fm_env='+.12')), ('SPACE', dict(verb_mix=.3))),
    macros=[('TINE', dict(fm_index=.26, fm_env=.5)), ('REED', dict(wt_morph=.3)), ('SUSTAIN', dict(amp_d=5500, amp_s=.4, amp_r=1400)), ('ROOM', dict(verb_mix=.34, verb_decay=5)),
            ('TREMBLE', dict(v2_bbd_rate=4.5, v2_bbd_depth=.9, v2_bbd_mix=.5)), ('BARK', dict(tube_drive=.66, tube_mix=1)), ('MUTE', dict(flt_a_cut=700)), ('WIDTH', dict(haas_width=.5, v2_bbd_mix=.65, ott_high=5))])

preset('Bronze Bell', C, 'Cinematic|Bell|Solemn|Metallic', 'A struck bronze bell with honest inharmonics and a long, dignified ring. Single notes, octaves, processions.',
    wt_morph=0, wt_drift=.3, wt_level=.75, **fm('3.5', .2, .2, 1.1, 0, .5, 4), **amp(2, 4200, 0, 2600), vel_amp=.6,
    flt_a_cut=7000, flt_a_res=0, flt_key=.3, **sub(.18, '-1', 0), **res('Bell', .22, 5, .5, .45, .15, .12), **hall(.22, 5, .8, 25, 260, .4), **eq(-3, 100, -1, 1, 3000), **chorus('Mode I', .2, .3, .4),
    lfo1=lfo('Sine', hz=.6, to=dict(wt_fine='+3')),
    vel=dict(fm_index='+.1', fm_env='+.14'), mw=dict(v2_bbd_mix=.65, v2_bbd_depth=1), at=dict(fm_index='+.08', res_mix='+.15'),
    xy=(('STRIKE', dict(fm_env='+.18')), ('CHURCH', dict(verb_mix=.38))),
    macros=[('STRIKE', dict(fm_env=.5)), ('ALLOY', dict(fm_index=.36, fm_fine=30)), ('DAMP', dict(amp_d=1000, amp_r=500, res_decay=.8)), ('CHURCH', dict(verb_mix=.42, verb_decay=10)),
            ('SWAY', dict(v2_bbd_mix=.7, v2_bbd_rate=1.4)), ('CAST', dict(res_mix=.6, res_bright=.8)), ('TOLL', dict(sub1_level=.6)), ('DISTANCE', dict(flt_a_cut=2000, verb_mix=.34))])

preset('Snowglobe', C, 'Cinematic|Celesta|Innocent|Delicate', 'Tiny bells behind glass. Celesta weight, short and clean, for the theme that returns at the end.',
    wt_table='Instruments - Mallet Vibra', wt_morph=.1, wt_oct='+1', wt_drift=.2, wt_level=.75, **fm('4', .06, .2, .12, 0, .7), **amp(2.5, 2000, 0, 1000), vel_amp=.6, **sub(.2, '0', 0), **drive(.45, .8, -8),
    flt_a_cut=8000, flt_a_res=0, flt_key=.2, **res('Bar', .16, 1.6, .55, .28, .1, .25), **hall(.2, 3.5, .6, 20, 380, .35), **eq(-6, 140, 0, 1, 3500, .35, 4), **chorus('Mode I', .15, .4, .35), **tape(0, 0, 0, 0, .7),
    lfo1=lfo('Wander', hz=.5, to=dict(wt_fine='+2')),
    vel=dict(fm_env='+.2', res_mix='+.1'), mw=dict(v2_bbd_mix=.6, vhs_wow=.25), at=dict(fm_index='+.14', res_mix='+.2'),
    xy=(('SPARKLE', dict(fm_env='+.18')), ('SPACE', dict(verb_mix=.36))),
    macros=[('SPARKLE', dict(fm_env=.5, ott_high=4)), ('GLASS', dict(fm_index=.26)), ('RING', dict(amp_d=4000, amp_r=2600)), ('SNOW', dict(verb_mix=.42, verb_decay=8)),
            ('WIND-UP', dict(vhs_wow=.45, vhs_drift=.5, v2_bbd_mix=.4, ott_high=-3)), ('WOOD', dict(res_mix=.6)), ('MUFFLE', dict(flt_a_cut=1500)), ('WIDTH', dict(v2_bbd_mix=.65, wt_drift=.7))])

preset('Glass Armonica', C, 'Cinematic|Glass|Haunting|Bowed', 'Wet fingers on rotating bowls. Speaks slowly, rings forever, and turns uncanny under aftertouch.',
    wt_table='Digital - Evo', wt_morph=.15, wt_drift=.35, wt_level=.95, **amp(20, 900, .85, 1600), vel_amp=.55,
    flt_a_cut=2100, flt_a_res=.04, flt_key=.35, **res('Bowl', .3, 5, .5, .18, .35, .18), **hall(.22, 4.5, .7, 28, 320, .35), **eq(-7, 130, 0, 0.8, 3000), **chorus('Mode I', .25, .35, .5), **tape(0, 0, 0, 0, 3.5),
    lfo1=lfo('Wander', hz=.3, to=dict(wt_morph='+.05', flt_a_cut='x1.15')), lfo2=vib(4.8, 4, .8),
    vel=dict(wt_morph='+.22', res_strike='+.2'), mw=dict(vhs_wow=.28, res_mix=.65), at=dict(wt_morph='+.4', flt_a_cut='x1.7'),
    xy=(('RIM', dict(wt_morph='+.25')), ('SPACE', dict(verb_mix=.36))),
    macros=[('RIM', dict(wt_morph=.7)), ('BOWLS', dict(res_mix=.6, res_bright=.65)), ('BOW', dict(amp_a=600, amp_r=3200)), ('HALL', dict(verb_mix=.42, verb_decay=9)),
            ('SPIN', dict(v2_bbd_mix=.75, v2_bbd_rate=3.5, lfo1_rate=3, wt_drift=.8)), ('STRIKE', dict(res_strike=.8, amp_a=5)), ('SHADE', dict(flt_a_cut=900)), ('WIDTH', dict(v2_bbd_mix=.6, wt_drift=.85, ott_high=7))])

preset('Upright Ghost', C, 'Cinematic|Piano|Eerie|Resonant', 'A prepared piano remembered by its own soundboard. The strings answer a little longer than they should.',
    wt_morph=.14, wt_drift=.3, wt_level=1, **fm('7', .02, .16, .16, 0, .4), **amp(3, 2200, 0, 420), vel_amp=.8,
    flt_a_cut=2200, flt_a_res=.02, flt_key=.5, **fenv(1, 520, .14, 300, .25), **res('Bar', .26, 4.5, .4, .24, .25, .3, .22, .12), **hall(.19, 3.8, .65, 22, 260, .45), **eq(-1, 100, 0, -1, 2400, .2, 1), **chorus('Mode II', 0, .5, .4), **drive(.62, .9, -9), **tape(.06, 0, .12, 0, .5),
    vel=dict(flt_a_cut='x2.2', res_bright='+.18'), mw=dict(v2_bbd_mix=.55, vhs_wow=.35), at=dict(res_mix=.8, flt_a_cut='x1.6'),
    lfo1=lfo('Wander', hz=.25, to=dict(res_pos='+.05')),
    xy=(('HAMMER', dict(res_bright='+.25')), ('HALL', dict(verb_mix=.34))),
    macros=[('HAMMER', dict(flt_a_cut=4200, res_bright=.75, fm_env=.4)), ('PREPARED', dict(res_stiff=.5, res_pos=.3)), ('PEDAL', dict(res_damper=0, res_decay=11, amp_r=1600)), ('HALL', dict(verb_mix=.4, verb_decay=8)),
            ('GHOST', dict(vhs_wow=.5, vhs_drift=.7, v2_bbd_mix=.5)), ('SOUNDBOARD', dict(res_mix=.85)), ('BODY', dict(ott_low=4, flt_a_cut='x.6', ott_high=-3)), ('WIDTH', dict(v2_bbd_mix=.6, ott_high=5))])

preset('Vibra Noir', C, 'Cinematic|Vibraphone|Noir|Cool', 'Vibraphone in an empty bar at two in the morning. The motor is on the mod wheel.',
    wt_table='Instruments - Vibraphone', wt_morph=.08, wt_drift=.2, wt_level=.8, **fm('4', .08, .16, .25, 0, .6), **amp(2, 2600, 0, 900), vel_amp=.6, **sub(.08, '-1', 0),
    flt_a_cut=4500, flt_a_res=0, flt_key=.35, **res('Bar', .15, 2, .5, .4, .1, .35), **hall(.18, 3.2, .6, 22, 300, .5), **eq(-3, 110, 0, 1, 3000, .25, 2), **chorus('Mode I', .2, .6, .4),
    lfo1=lfo('Sine', hz=4.2, to=dict(wt_level='-.12', sub1_level='-.02')), lfo2=lfo('Wander', hz=.3, to=dict(wt_fine='+1.5')),
    vel=dict(fm_env='+.2', fm_index='+.06'), mw=dict(lfo1_rate=6.5, v2_bbd_mix=.7), at=dict(fm_index='+.12', flt_a_cut='x1.6'),
    xy=(('MALLET', dict(fm_env='+.16')), ('CLUB', dict(verb_mix=.34))),
    macros=[('MALLET', dict(fm_env=.42, flt_a_cut=9000)), ('BARS', dict(fm_index=.28)), ('DAMPER', dict(amp_d=600, amp_r=250)), ('CLUB', dict(verb_mix=.38, verb_decay=6)),
            ('MOTOR', dict(v2_bbd_mix=.75, v2_bbd_rate=5, v2_bbd_depth=.8)), ('WOOD', dict(res_mix=.6, res_bright=.7)), ('SMOKE', dict(flt_a_cut=900)), ('DEPTH', dict(sub1_level=.4))])

preset('Nave Organ', C, 'Cinematic|Organ|Sacred|Grand', 'Pipe organ principals in a stone building, with real wind noise and a slow chiff. Full chords, full length, no hurry.',
    wt_table='Basics - Sine to Square', wt_morph=.55, wt_drift=.02, wt_level=.7, wt_pwm=.08, wt_pwm_rate=.4, **amp(38, 300, .95, 320), vel_amp=.5, **sub(.35, '0', .0, .28, '-1', 0),
    flt_a_cut=2600, flt_a_res=.06, flt_key=.4, **fenv(2, 110, .3, 200, .14), **chorus('Mode I', .22, .35, .4), **hall(.25, 5.5, .9, 30, 200, .4), **eq(-3, 90, -.5, 1.5, 2600), **wide(), **drive(.4, .15, -10),
    noise_on='On', noise_hiss=.06, noise_tone=.6, noise_dyn=1,
    lfo1=lfo('Wander', hz=.5, to=dict(wt_level='+.04')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(wt_morph=1, flt_a_cut='x1.9'), at=dict(flt_a_cut='x2', noise_hiss='+.08'),
    xy=(('REEDS', dict(wt_morph='+.35')), ('STONE', dict(verb_mix=.4))),
    macros=[('SWELL', dict(flt_a_cut=8500)), ('REEDS', dict(wt_morph=1, ott_high=5)), ('CHIFF', dict(flt_env=.42, noise_hiss=.2)), ('STONE', dict(verb_mix=.44, verb_decay=11)),
            ('TREMULANT', dict(v2_bbd_rate=5.5, v2_bbd_mix=.6, v2_bbd_depth=.8)), ('BLOWER', dict(noise_hiss=.3, tube_mix=.8)), ('PEDAL', dict(sub2_level=.7, ott_low=1)), ('WIDTH', dict(haas_width=.6, wt_drift=.9, v2_bbd_mix=.55))])


# ================================================================================================= PLUCKS & PULSES
C = 'Cine Pluck'

preset('Kinetic Thread', C, 'Cinematic|Ostinato|Tense|Analog', 'The engine under a chase. A tight analogue pluck whose decay and cutoff are made to be ridden across sixteen bars.',
    wt_morph=.3, wt_drift=.25, wt_level=1, wt_pwm=.15, wt_pwm_rate=.3, **sub(.2, '-1', .5), **amp(2, 700, .16, 160), vel_amp=.6,
    flt_a_cut=620, flt_a_res=.24, flt_key=.55, flt_drive=.22, **fenv(1, 250, .18, 150, .42), **chorus('Mode I', .22, .4, .4), **hall(.13, 2, .5, 18, 320), **eq(-4, 100, -1, 2, 2600, .3, 6), **drive(.55, .6, -9),
    lfo1=lfo('Sine', hz=.1, to=dict(flt_a_cut='x1.35')), lfo2=lfo('S&H', div='1/16', to=dict(flt_a_cut='x1.12'), smooth=.2),
    vel=dict(flt_a_cut='x1.9', fenv_d='x1.6'), mw=dict(flt_a_cut='x3', flt_a_res='+.15'), at=dict(flt_a_cut='x2', fenv_d='x1.8'),
    xy=(('OPEN', dict(flt_a_cut='x2.4')), ('SNAP', dict(fenv_d='x2.2'))),
    macros=[('OPEN', dict(flt_a_cut=2400)), ('PULSE', dict(wt_morph=.43, wt_pwm=.6)), ('DECAY', dict(fenv_d=700, amp_d=1300, amp_r=500)), ('SPACE', dict(verb_mix=.32, verb_decay=4)),
            ('EDGE', dict(flt_a_res=.62, flt_env=.52)), ('DRIVE', dict(tube_mix=.95, flt_drive=.45, flt_a_cut='x1.4')), ('WEIGHT', dict(sub1_level=.5)), ('WIDTH', dict(v2_bbd_mix=.65, wt_drift=.7, ott_high=6))])

preset('Time Dilation', C, 'Cinematic|Arpeggio|Cosmic|Muted', 'Muted pulses falling into a very large dark. Made for arpeggios that start as a heartbeat and end as a horizon.',
    wt_table='Basics - Triangle Saw', wt_morph=.3, wt_drift=.3, wt_level=1, **amp(3, 900, .12, 320), vel_amp=.6, **sub(.14, '0', .3),
    flt_a_cut=820, flt_a_res=.14, flt_key=.5, **fenv(1, 320, .2, 250, .32), **chorus('Mode I', .3, .4, .5), **hall(.24, 5.5, .85, 30, 340, .4), **eq(-5, 110, -.5, 2, 2600, .3, 6), **wide(), **drive(.55, .6, -9),
    lfo1=lfo('Sine', div='4 bar', to=dict(flt_a_cut='x1.6')), lfo2=lfo('Wander', hz=.3, to=dict(wt_morph='+.12')),
    vel=dict(flt_a_cut='x2.1', fenv_d='x1.4'), mw=dict(flt_a_cut='x2.8', verb_mix='+.08'), at=dict(flt_a_cut='x2', amp_d='x2'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('VOID', dict(verb_mix=.4))),
    macros=[('OPEN', dict(flt_a_cut=3200)), ('TONE', dict(wt_morph=.8, sub1_shape=1)), ('STRETCH', dict(amp_d=1800, fenv_d=700, amp_r=1200)), ('VOID', dict(verb_mix=.38, verb_decay=10)),
            ('PULSAR', dict(flt_a_res=.45)), ('HEAT', dict(tube_mix=.95, flt_a_cut='x1.3')), ('MASS', dict(sub1_level=.26, ott_low=-2.5, sub1_shape=.9, flt_a_cut='x.8')), ('WIDTH', dict(haas_width=.6, v2_bbd_mix=.65, ott_high=5, wt_drift=.8))])

preset('Nylon Dusk', C, 'Cinematic|Guitar|Organic|Warm', 'Nylon strings and a wooden box. Softly plucked with the thumb, modelled rather than sampled, so every note is its own.',
    wt_table='Instruments - Nylon Guitar', wt_morph=.15, wt_drift=.2, wt_level=1, **amp(3, 1200, 0, 240), vel_amp=.6,
    flt_a_cut=1500, flt_a_res=.02, flt_key=.5, **fenv(1, 220, .1, 120, .2), **res('String', .44, 2.8, .32, .28, .25, .45, .04, .2), form_on='On', form_body=.35, form_mix=.12, form_vowel=2, form_res=.2, **hall(.16, 2.6, .55, 18, 280, .45), **eq(-1, 100, 0, -2, 2600, .2, 1), **drive(.62, .9, -9), **chorus('Mode I', 0, .4, .35), **tape(0, 0, 0, 0, 4),
    vel=dict(res_bright='+.28', res_pos='-.08'), mw=dict(vhs_wow=.25, v2_bbd_mix=.4), at=dict(res_bright='+.25', form_mix='+.25'),
    lfo1=lfo('Wander', hz=.4, to=dict(res_pos='+.012')),
    xy=(('NAIL', dict(res_bright='+.3')), ('ROOM', dict(verb_mix=.32))),
    macros=[('NAIL', dict(res_bright=.75, flt_a_cut=2400)), ('BRIDGE', dict(res_pos=.09)), ('RING', dict(res_decay=7, res_damper=.05)), ('ROOM', dict(verb_mix=.36, verb_decay=5)),
            ('TREMOLO', dict(vhs_wow=.75, vhs_flutter=.7, v2_bbd_mix=.4)), ('MUTE', dict(res_decay=.45, res_bright=.25)), ('BODY', dict(form_mix=.55, form_body=.8)), ('CHORUS', dict(v2_bbd_mix=.65, ott_high=6))])

preset('Pizzicato Section', C, 'Cinematic|Strings|Playful|Tight', 'A dry pizzicato section, close and quick. Layers under bowed strings or carries a sly ostinato alone.',
    wt_table='Basics - Triangle Saw', wt_morph=.5, wt_drift=.5, wt_level=1, **amp(4, 640, .05, 170), vel_amp=.65, **sub(.1, '0', .3),
    flt_a_cut=900, flt_a_res=.05, flt_key=.5, **fenv(2, 170, .08, 100, .34), **res('String', .34, .55, .4, .4, .3, .75, .06, .25), form_on='On', form_body=.5, form_mix=.16, form_vowel=1.4, form_res=.25, **hall(.18, 2.2, .6, 20, 280, .5), **eq(-3, 100, 0, 1, 2400, .2, 1), **drive(.66, .9, -9), **chorus('Ensemble', .25, .6, .35),
    vel=dict(flt_a_cut='x2.2', res_bright='+.2'), mw=dict(v2_bbd_mix=.7, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', res_decay=1.6),
    lfo1=lfo('Wander', hz=.6, to=dict(res_pos='+.05', wt_morph='+.15')),
    xy=(('BITE', dict(flt_a_cut='x2')), ('HALL', dict(verb_mix=.34))),
    macros=[('BITE', dict(flt_a_cut=3600, ott_high=4)), ('GUT', dict(wt_morph=.05, res_mix=.75, res_stiff=.3)), ('RING', dict(amp_d=900, res_decay=2.5, res_damper=.2)), ('HALL', dict(verb_mix=.4, verb_decay=4.5)),
            ('SECTION', dict(v2_bbd_mix=.75, wt_drift=1)), ('SNAP', dict(flt_env=.62, res_bright=.8)), ('CELLI', dict(sub1_level=.3, ott_low=-1)), ('DISTANCE', dict(flt_a_cut=420, verb_mix=.3))])

preset('Rain Grid', C, 'Cinematic|Pulse|Hypnotic|Tempo', 'Hold a chord: it rains in sixteenths. A tempo-locked pulse pad with a slow weather system moving through the filter.',
    wt_morph=.36, wt_pwm=.3, wt_pwm_rate=.25, wt_drift=.5, wt_level=.75, **amp(4, 400, .9, 380), vel_amp=.55, **sub(.1, '0', .5),
    flt_a_cut=1000, flt_a_res=.2, flt_key=.5, flt_drive=.15, **chorus('Mode I', .3, .45, .5), **hall(.2, 3.8, .7, 25, 320), **eq(-6, 120, -.5, 3, 2600), **wide(), **drive(.45, 0, -12),
    lfo1=lfo('Ramp Down', div='1/16', to=dict(wt_level='-.55', sub1_level='-.1', flt_a_cut='x.7'), uni=True, phase=0, smooth=.06, warp=-.2), lfo2=lfo('Sine', div='4 bar', to=dict(flt_a_cut='x1.9')), lfo3=lfo('Wander', hz=.3, to=dict(wt_pwm='+.15')),
    vel=dict(flt_a_cut='x1.8', flt_a_res='+.08'), mw=dict(flt_a_cut='x2.4', verb_mix='+.06'), at=dict(flt_a_cut='x2', tube_mix=.7),
    xy=(('STORM', dict(flt_a_cut='x2.2')), ('SPACE', dict(verb_mix=.34))),
    macros=[('STORM', dict(flt_a_cut=4500)), ('CHORD', dict(wt_morph=.55, wt_pwm=.85)), ('SWELL', dict(amp_a=900, amp_r=1600)), ('SKY', dict(verb_mix=.4, verb_decay=8)),
            ('PUDDLE', dict(flt_a_res=.6)), ('THUNDER', dict(tube_mix=1, flt_drive=.5, flt_a_cut='x1.2')), ('GROUND', dict(sub1_level=.28, ott_low=-3)), ('WIDTH', dict(haas_width=.65, v2_bbd_mix=.7, ott_high=7, wt_drift=.9))])

preset('Rosewood', C, 'Cinematic|Marimba|Wooden|Minimal', 'Low rosewood bars and soft mallets. Minimalist patterns, quiet tension, desert light.',
    wt_table='Instruments - Mallet Vibra', wt_morph=.02, wt_drift=.15, wt_level=.95, **fm('4', .04, .16, .06, 0, .6), **amp(2.5, 760, 0, 260), vel_amp=.65, **sub(.22, '0', 0),
    flt_a_cut=2600, flt_a_res=0, flt_key=.4, **res('Bar', .26, .8, .45, .35, .1, .6), **hall(.17, 2.4, .55, 18, 260, .5), **eq(-1, 90, 0, 2, 2600, .2, 1), **drive(.6, .9, -9), **chorus('Mode I', 0, .4, .4),
    vel=dict(fm_env='+.22', flt_a_cut='x1.8'), mw=dict(v2_bbd_mix=.55, v2_bbd_rate=2), at=dict(res_mix=.6, fm_index='+.12'),
    lfo1=lfo('Wander', hz=.5, to=dict(wt_fine='+1.5')),
    xy=(('MALLET', dict(fm_env='+.2')), ('ROOM', dict(verb_mix=.32))),
    macros=[('MALLET', dict(fm_env=.46, flt_a_cut=7000)), ('BARS', dict(res_mix=.7, res_bright=.75)), ('RING', dict(amp_d=1800, amp_r=900, res_decay=2.2)), ('ROOM', dict(verb_mix=.38, verb_decay=5)),
            ('ROLL', dict(v2_bbd_mix=.6, v2_bbd_rate=4.5, v2_bbd_depth=.8)), ('GLASS', dict(fm_index=.3)), ('RESONATOR', dict(sub1_level=.6, ott_low=3)), ('SOFT', dict(flt_a_cut=600))])


# ================================================================================================= BASSES
C = 'Cine Bass'


def mono(g=55, mode='Legato'): return dict(voice_mode=mode, glide=g)


def dry(mix=.04): return hall(mix, 1.8, .45, 10, 450, .55)


preset('Tectonic Floor', C, 'Cinematic|Sub|Deep|Clean', 'The floor of the room. A pure, tuned sub with just enough harmonic to be heard on a laptop, flat in level across two octaves.',
    wt_table='Basics - Sub Sine 02', wt_morph=.6, wt_level=.85, wt_drift=.05, **sub(.5, '0', .04, .0, '-1', 0), sub_weight=.12, **mono(50), **amp(6, 600, .9, 180), vel_amp=.5,
    flt_a_cut=480, flt_a_res=.05, flt_key=.6, flt_drive=.25, **fenv(4, 400, .4, 200, .16), **dry(0), **eq(0, 70, -1, 2, 1000), **drive(.55, .5, -12), mono_freq=220,
    lfo1=lfo('Wander', hz=.2, to=dict(wt_morph='+.08')),
    vel=dict(flt_a_cut='x2.4', sub_weight='+.15'), mw=dict(flt_a_cut='x3', tube_mix=.7), at=dict(tube_mix=.8, flt_a_cut='x1.8'),
    xy=(('GRIT', dict(tube_mix=.75)), ('TONE', dict(flt_a_cut='x2.4'))),
    macros=[('TONE', dict(flt_a_cut=3000)), ('HARMONIC', dict(wt_morph=.95, wt_level=1)), ('DECAY', dict(amp_s=.5, amp_d=420)), ('ROOM', dict(verb_mix=.2, verb_decay=3)),
            ('MOTION', dict(lfo1_rate=3, wt_pwm=.7, flt_a_res=.3)), ('GRIT', dict(tube_drive=.68, tube_mix=1)), ('ABYSS', dict(sub2_level=.45, wt_level=.3)), ('PUNCH', dict(flt_env=.6, fenv_d=160))])

preset('Hollow Earth', C, 'Cinematic|Score Bass|Swelling|Dark', 'Low synth brass for the bottom of the score. Long notes open slowly, like a door at the end of a corridor.',
    wt_morph=.29, wt_level=.75, wt_drift=.02, wt_pwm=.12, wt_pwm_rate=.2, **sub(.2, '0', .0), **mono(70), **amp(25, 900, .9, 350), vel_amp=.5,
    flt_a_cut=360, flt_a_res=.16, flt_key=.5, flt_drive=.3, **fenv(900, 2200, .55, 500, .36), **dry(.05), **eq(0, 80, -1.5, 3, 1500), **drive(.5, .3, -11), **chorus('Mode I', .2, .3, .4), mono_freq=180,
    lfo1=lfo('Wander', hz=.25, to=dict(flt_a_cut='x1.2', wt_pwm='+.1')),
    vel=dict(flt_env='+.16', fenv_a='x.4'), mw=dict(flt_a_cut='x2.6', tube_mix=.7), at=dict(flt_a_cut='x2.2', flt_a_res='+.12'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('HEAT', dict(tube_mix=.75))),
    macros=[('OPEN', dict(flt_a_cut=1600)), ('REED', dict(wt_morph=.46, wt_pwm=.7, flt_a_cut='x1.3')), ('ATTACK', dict(fenv_a=4, fenv_d=700, amp_a=3)), ('CAVERN', dict(verb_mix=.24, verb_decay=5)),
            ('SNARL', dict(flt_a_res=.62, flt_a_cut='x1.15')), ('HEAT', dict(tube_drive=.64, tube_mix=1)), ('ABYSS', dict(sub1_level=.65, flt_a_cut='x.85')), ('WIDTH', dict(v2_bbd_mix=.65, ott_high=6))])

preset('Pulse Engine', C, 'Cinematic|Ostinato|Driving|Tempo', 'Hold one note and the engine runs. Eighth-note pulses with a sixteenth ghost, locked to tempo and ready to build for two minutes.',
    wt_table='Digital - Synth Brass', wt_morph=.48, wt_level=.8, wt_drift=.02, **sub(.22, '0', .0), **mono(40), **amp(3, 500, .9, 120), vel_amp=.5,
    flt_a_cut=560, flt_a_res=.22, flt_key=.45, flt_drive=.3, **dry(.04), **eq(0, 75, -1, 3, 1500), **drive(.5, .3, -11), mono_freq=200,
    lfo1=lfo('Ramp Down', div='1/8', to=dict(flt_a_cut='x3.2', wt_level='+.12'), uni=True, warp=-.35, smooth=.03), lfo2=lfo('Ramp Down', div='1/16', to=dict(sub1_level='-.1', wt_level='-.22'), uni=True, phase=.5, smooth=.05), lfo3=lfo('Sine', div='4 bar', to=dict(flt_a_cut='x1.4')),
    vel=dict(flt_a_cut='x2', flt_drive='+.15'), mw=dict(flt_a_cut='x2.6', flt_a_res='+.12'), at=dict(tube_mix=.8, flt_a_cut='x1.6'),
    xy=(('BUILD', dict(flt_a_cut='x2.2')), ('EDGE', dict(flt_a_res='+.25'))),
    macros=[('BUILD', dict(flt_a_cut=2400)), ('TEETH', dict(wt_morph=.2)), ('LENGTH', dict(amp_r=600, amp_a=20, flt_a_cut='x.7')), ('SPACE', dict(verb_mix=.2, verb_decay=3)),
            ('EDGE', dict(flt_a_res=.55)), ('OVERLOAD', dict(tube_drive=.66, tube_mix=1)), ('WEIGHT', dict(sub1_level=.5)), ('WIDTH', dict(wt_pwm=.6, wt_drift=.6, ott_high=5))])

preset('Contrabass Shadow', C, 'Cinematic|Strings|Bowed|Low', 'Bowed basses in the dark: weight from the body, grain from the bow. Doubles low strings or stands in for them.',
    wt_table='Instruments - ST Cello Solo', wt_morph=.35, wt_level=.85, wt_drift=.02, wt_pwm=.1, wt_pwm_rate=.4, **sub(.2, '0', .15), **amp(120, 800, .9, 320), vel_amp=.5, **mono(60),
    flt_a_cut=1300, flt_a_res=.08, flt_key=.5, flt_drive=.25, **fenv(150, 700, .6, 350, .18), form_on='On', form_body=.8, form_mix=.2, form_vowel=2.2, form_res=.3, **hall(.08, 2.4, .55, 15, 350, .5), **eq(0, 80, 0, 4, 1600), **drive(.5, .35, -11), mono_freq=180,
    noise_on='On', noise_hiss=.05, noise_tone=.35, noise_dyn=1,
    lfo1=lfo('Wander', hz=.8, to=dict(wt_morph='+.12', flt_a_cut='x1.15')), lfo2=vib(4.6, 5, .9),
    vel=dict(flt_a_cut='x2', amp_a='x.3'), mw=dict(flt_a_cut='x2.2', wt_morph=.75), at=dict(tube_mix=.85, flt_a_cut='x1.6'),
    xy=(('BOW', dict(flt_a_cut='x2')), ('HALL', dict(verb_mix=.22))),
    macros=[('ROSIN', dict(flt_a_cut=4500, ott_high=7)), ('STRING', dict(wt_morph=.95)), ('LEGATO', dict(amp_a=500, amp_r=900)), ('HALL', dict(verb_mix=.28, verb_decay=5)),
            ('TREMOR', dict(lfo2_rate=8, lfo1_rate=4, wt_drift=.9, wt_pwm=.6, wt_pwm_rate=4)), ('GRIP', dict(tube_drive=.64, tube_mix=1)), ('BODY', dict(form_mix=.5, sub1_level=.4)), ('COLUMN', dict(flt_a_cut=400))])

preset('Colossus', C, 'Cinematic|Analog|Huge|Detuned', 'A wall of doubled saws, voiced to stay clear below eighty hertz. The line everyone remembers from the trailer.',
    wt_table='Basics - Saw Dual 01', wt_morph=.5, wt_level=.95, wt_drift=.45, wt_pwm=.2, wt_pwm_rate=.3, **mono(65), **amp(4, 900, .85, 200), vel_amp=.5,
    flt_a_cut=650, flt_a_res=.12, flt_key=.5, flt_drive=.35, **fenv(4, 650, .3, 300, .3), **dry(.04), **eq(0, 75, -1, 3, 1800), **drive(.5, .4, -11), **chorus('Mode I', .22, .35, .4), mono_freq=200,
    lfo1=lfo('Wander', hz=.3, to=dict(flt_a_cut='x1.2', wt_morph='+.1')),
    vel=dict(flt_a_cut='x1.8', flt_env='+.1'), mw=dict(flt_a_cut='x2.8', flt_a_res='+.1'), at=dict(tube_mix=.9, flt_a_cut='x1.7'),
    xy=(('OPEN', dict(flt_a_cut='x2.4')), ('FURY', dict(tube_mix=.85))),
    macros=[('OPEN', dict(flt_a_cut=3600)), ('DETUNE', dict(wt_morph=.9, wt_drift=.9)), ('DECAY', dict(amp_s=.45, amp_d=600, fenv_d=160, fenv_s=.1)), ('SPACE', dict(verb_mix=.22, verb_decay=4)),
            ('SNARL', dict(flt_a_res=.52)), ('FURY', dict(tube_drive=.7, tube_mix=1)), ('ABYSS', dict(ott_low=5, ott_lox=95, flt_a_cut='x.8')), ('WIDTH', dict(v2_bbd_mix=.7, ott_high=6))])

preset('Nocturne Reese', C, 'Cinematic|Reese|Moving|Night', 'Slow phase movement over a steady root. City-at-night bass that never sits still and never loses the root.',
    wt_table='Basics - Saw Reece', wt_morph=.25, wt_level=.8, wt_drift=.3, wt_pwm=.22, wt_pwm_rate=.23, **mono(80), **amp(8, 800, .9, 220), vel_amp=.5,
    flt_a_cut=1100, flt_a_res=.12, flt_key=.5, flt_drive=.25, **fenv(5, 900, .5, 300, .14), **dry(.05), **eq(1, 75, -1, 3, 1600), **drive(.5, .3, -11), **chorus('Mode II', .25, .3, .5), mono_freq=200, v2_disp_stages='6 Stg', v2_disp_freq=220, v2_disp_pinch=.4,
    lfo1=lfo('Sine', hz=.17, to=dict(wt_morph='+.1', v2_disp_freq='x1.6')), lfo2=lfo('Wander', hz=.4, to=dict(flt_a_cut='x1.2')),
    vel=dict(flt_a_cut='x1.7', wt_pwm='+.15'), mw=dict(flt_a_cut='x2.6', wt_pwm_rate=1.6), at=dict(tube_mix=.85, flt_a_cut='x1.6'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('CHURN', dict(wt_pwm=.8))),
    macros=[('OPEN', dict(flt_a_cut=4200)), ('PHASE', dict(v2_disp_freq=900, v2_disp_pinch=.85, wt_morph=.8, flt_a_cut='x1.3')), ('DECAY', dict(amp_s=.5, amp_d=500, flt_env=.3, fenv_d=240, fenv_s=.1)), ('SPACE', dict(verb_mix=.22, verb_decay=3.5)),
            ('CHURN', dict(wt_pwm=1, wt_pwm_rate=3, lfo2_rate=3)), ('GRIT', dict(tube_drive=.66, tube_mix=1)), ('ANCHOR', dict(ott_low=5.5, ott_lox=95, flt_a_cut='x.8')), ('WIDTH', dict(v2_bbd_mix=.75, v2_bbd_depth=.9, ott_high=9))])

preset('Dive Bell', C, 'Cinematic|Plucked|Tight|Deep', 'A plucked sub with a bronze attack: definition for pizzicato lows, heartbeat pulses and sparse tension cues.',
    wt_morph=0, wt_level=1, wt_drift=.1, **fm('2', .2, .34, .2, 0, .3), **sub(.12, '0', .03), **amp(4, 4200, 0, 260), vel_amp=.85, **mono(0, 'Mono'), crush_on='On', crush_mix=0, crush_bits=9, crush_rate=14000,
    flt_a_cut=1800, flt_a_res=.04, flt_key=.5, flt_drive=.2, **fenv(1, 180, .1, 150, .2), **hall(.08, 2.6, .6, 12, 420, .5), **eq(0, 70, -1, 2, 1500), **drive(.66, .9, -11), mono_freq=220,
    lfo1=lfo('Wander', hz=.3, to=dict(fm_index='+.03')),
    vel=dict(fm_env='+.22', flt_a_cut='x1.6'), mw=dict(fm_index='+.22', tube_mix=.75), at=dict(fm_index='+.2', flt_a_cut='x1.5'),
    xy=(('STRIKE', dict(fm_env='+.25')), ('DEPTH', dict(verb_mix=.22))),
    macros=[('STRIKE', dict(fm_env=.65, fm_decay=.25)), ('BRONZE', dict(fm_index=.4)), ('RING', dict(amp_d=6500, amp_r=1200)), ('DEPTH', dict(verb_mix=.28, verb_decay=6)),
            ('SWAY', dict(fm_fine=14, lfo1_rate=4, fm_index='+.12')), ('RUST', dict(tube_drive=.76, tube_mix=1, crush_mix=.35)), ('WATER', dict(flt_a_cut=420)), ('HEART', dict(amp_d=700, fm_decay=.05, flt_env=.45))])


# ================================================================================================= LEADS
C = 'Cine Lead'

preset('Lone Horn', C, 'Cinematic|Brass|Noble|Solo', 'A single horn across a valley. Round at low velocity, golden at high; the bell opens under aftertouch.',
    wt_table='Digital - Acid Saw 02', wt_morph=.22, wt_level=.8, wt_drift=.2, **mono(60), **amp(45, 500, .85, 320), vel_amp=.5,
    flt_a_cut=700, flt_a_res=.08, flt_key=.6, flt_drive=.2, **fenv(90, 700, .6, 350, .2), **hall(.2, 3.6, .7, 30, 320, .45), **eq(-5, 120, 0, 2, 2600), **drive(.5, .35, -11), **chorus('Mode I', .18, .4, .35), **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Wander', hz=.6, to=dict(flt_a_cut='x1.1')), lfo2=vib(5, 8, .9),
    vel=dict(flt_a_cut='x2.4', amp_a='x.35'), mw=dict(vhs_wow=.2, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2.2', tube_mix=.7),
    xy=(('BELL', dict(flt_a_cut='x2')), ('VALLEY', dict(verb_mix=.34))),
    macros=[('BELL', dict(flt_a_cut=3200)), ('METAL', dict(wt_morph=.0, ott_high=4)), ('LEGATO', dict(amp_a=320, fenv_a=600, flt_env=.34, glide=220, amp_r=900)), ('VALLEY', dict(verb_mix=.38, verb_decay=7)),
            ('VIBRATO', dict(vhs_wow=.4, v2_bbd_mix=.45)), ('POWER', dict(tube_drive=.66, tube_mix=1)), ('MUTE', dict(flt_a_res=.35, flt_a_cut='x.65')), ('SECTION', dict(v2_bbd_mix=.7, wt_drift=.8, wt_pwm=.3))])

preset('Violin Ghost', C, 'Cinematic|Strings|Solo|Yearning', 'A solo violin heard through a closed door. Vibrato arrives late, the bow follows your hand.',
    wt_morph=.28, wt_level=.8, wt_drift=.25, wt_pwm=.1, wt_pwm_rate=.7, **mono(70), **amp(90, 500, .9, 300), vel_amp=.5,
    flt_a_cut=1900, flt_a_res=.08, flt_key=.5, **fenv(110, 600, .7, 350, .12), form_on='On', form_body=.8, form_mix=.34, form_vowel=1.2, form_res=.3, **hall(.2, 3.4, .65, 28, 350, .45), **eq(-6, 140, 0, 2, 2600), **drive(.45, .25, -10), **chorus('Mode I', .12, .4, .3), **tape(0, 0, 0, 0, 4),
    noise_on='On', noise_hiss=.04, noise_tone=.6, noise_dyn=1,
    lfo1=lfo('Wander', hz=1.1, to=dict(flt_a_cut='x1.15', wt_morph='+.02')), lfo2=vib(5.8, 13, .55),
    vel=dict(flt_a_cut='x2', amp_a='x.35'), mw=dict(vhs_wow=.2, flt_a_cut='x1.7'), at=dict(flt_a_cut='x1.9', form_mix='+.2'),
    xy=(('BOW', dict(flt_a_cut='x1.8')), ('HALL', dict(verb_mix=.34))),
    macros=[('ROSIN', dict(flt_a_cut=6000, noise_hiss=.14)), ('WOOD', dict(form_mix=.55, form_body=.9)), ('LEGATO', dict(amp_a=320, glide=260, amp_r=800)), ('HALL', dict(verb_mix=.38, verb_decay=6)),
            ('VIBRATO', dict(vhs_wow=.4, lfo2_rate=6.6, v2_bbd_mix=.35)), ('GRIP', dict(tube_drive=.6, tube_mix=.9)), ('SORDINO', dict(flt_a_cut=850, form_vowel=3)), ('DUET', dict(v2_bbd_mix=.65, wt_drift=.85))])

preset('Ether Line', C, 'Cinematic|Glide|Pure|Otherworldly', 'A gliding sine with a human tremble, somewhere between a voice and a saw blade. One finger, long slides.',
    wt_table='Basics - Sine to Saw', wt_morph=.2, wt_level=.85, wt_drift=.15, **mono(150), **amp(60, 400, .95, 350), vel_amp=.45,
    flt_a_cut=3200, flt_a_res=.05, flt_key=.4, **hall(.22, 4.5, .75, 30, 380, .4), **eq(-6, 140, 0, 2, 2600), **drive(.5, .2, -12), **chorus('Mode I', .15, .4, .35), **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Sine', hz=5.6, to=dict(wt_fine='+16', wt_level='+.04'), mode='Retrig', fade=.5), lfo2=lfo('Wander', hz=.7, to=dict(wt_morph='+.06')),
    vel=dict(wt_morph='+.16', amp_a='x.4'), mw=dict(vhs_wow=.25, wt_morph='+.25'), at=dict(wt_morph='+.3', flt_a_cut='x1.6'),
    xy=(('VOICE', dict(wt_morph='+.18')), ('SPACE', dict(verb_mix=.36))),
    macros=[('VOICE', dict(wt_morph=.75)), ('HOLLOW', dict(fm_index=.22)), ('SLUR', dict(glide=420, amp_a=380, wt_morph='+.14')), ('SPACE', dict(verb_mix=.42, verb_decay=9)),
            ('TREMBLE', dict(lfo1_rate=7.5, vhs_flutter=.7, vhs_wow=.3, v2_bbd_mix=.6, v2_bbd_depth=.8)), ('SAW', dict(tube_drive=.72, tube_mix=1)), ('DISTANCE', dict(flt_a_cut=700, verb_mix=.34)), ('WIDTH', dict(v2_bbd_mix=.7, wt_drift=.7))], **fm('2', 0, 0, .3))

preset('Hero Brass', C, 'Cinematic|Brass|Triumphant|Polyphonic', 'The poster brass: polyphonic, proud, immediate. Velocity is the conductor; hit it and the section stands up.',
    wt_morph=.29, wt_level=.75, wt_drift=.5, wt_pwm=.18, wt_pwm_rate=.5, **sub(.2, '-1', .75), **amp(22, 700, .82, 260), vel_amp=.55,
    flt_a_cut=520, flt_a_res=.1, flt_key=.6, flt_drive=.2, **fenv(55, 900, .5, 300, .32), **chorus('Ensemble', .28, .6, .4), **hall(.17, 3, .65, 22, 320, .45), **eq(-5, 120, 0, 2, 2600), **drive(.5, .3, -11), **wide(),
    lfo1=lfo('Wander', hz=.5, to=dict(flt_a_cut='x1.1')), lfo2=vib(5, 5, 1),
    vel=dict(flt_a_cut='x2.2', amp_a='x.4'), mw=dict(flt_a_cut='x2.2', v2_bbd_mix=.55), at=dict(flt_a_cut='x2.2', tube_mix=.7),
    xy=(('BLAZE', dict(flt_a_cut='x2')), ('HALL', dict(verb_mix=.32))),
    macros=[('BLAZE', dict(flt_a_cut=2800)), ('SECTION', dict(wt_drift=.95, v2_bbd_mix=.9, v2_bbd_depth=.9, ott_high=5)), ('SWELL', dict(amp_a=700, fenv_a=1400, amp_r=1200)), ('HALL', dict(verb_mix=.36, verb_decay=6)),
            ('SHAKE', dict(v2_bbd_rate=5.5, v2_bbd_depth=.8, v2_bbd_mix=.6, lfo2_rate=6.5)), ('POWER', dict(tube_drive=.66, tube_mix=1)), ('LOW BRASS', dict(sub1_level=.5, ott_low=-2)), ('STAB', dict(amp_s=.5, amp_d=420, fenv_d=260, flt_env=.42))])

preset('Reed of Dawn', C, 'Cinematic|Woodwind|Breathy|Ancient', 'An old double reed at first light, breath before tone. Slow ornaments, wide vibrato, desert air.',
    wt_table='Basics - Square Morph 01', wt_morph=.14, wt_level=.75, wt_drift=.2, wt_pw=.42, wt_pwm=.06, wt_pwm_rate=.9, **mono(110), **amp(70, 400, .9, 280), vel_amp=.5,
    flt_a_cut=1500, flt_a_res=.14, flt_key=.5, **fenv(80, 500, .7, 300, .12), form_on='On', form_vowel=3.2, form_mix=.25, form_res=.35, form_body=.3, **hall(.22, 4.2, .75, 30, 380, .42), **eq(-6, 140, 0, 1, 2600), **drive(.45, .25, -10), **chorus('Mode I', .1, .4, .3), **tape(0, 0, 0, 0, 3.8),
    noise_on='On', noise_hiss=.1, noise_tone=.5, noise_dyn=1,
    lfo1=lfo('Wander', hz=.9, to=dict(flt_a_cut='x1.15', form_vowel='+.3')), lfo2=vib(4.9, 14, .7),
    vel=dict(flt_a_cut='x1.9', amp_a='x.4'), mw=dict(vhs_wow=.25, form_vowel='-1.5'), at=dict(flt_a_cut='x1.9', noise_hiss='+.12'),
    xy=(('MOUTH', dict(form_vowel='-1.4')), ('DESERT', dict(verb_mix=.36))),
    macros=[('REED', dict(flt_a_cut=4500)), ('MOUTH', dict(form_vowel=1, form_mix=.4)), ('LEGATO', dict(glide=320, amp_a=340, form_vowel=2, flt_a_cut='x.75')), ('DESERT', dict(verb_mix=.42, verb_decay=9)),
            ('ORNAMENT', dict(vhs_wow=.4, lfo2_rate=6.2, wt_pwm=.4)), ('BREATH', dict(noise_hiss=.6, noise_tone=.75)), ('BARREL', dict(flt_a_cut=700)), ('TWIN', dict(v2_bbd_mix=.65, wt_drift=.85))])

preset('Aurora Line', C, 'Cinematic|Soft Lead|Wide|Emotional', 'A wide, soft saw line for the theme over everything. Sits on top without shouting and melts into its own tail.',
    wt_table='Basics - Saw Morph 03', wt_morph=.5, wt_level=.75, wt_drift=.55, wt_pwm=.3, wt_pwm_rate=.5, **sub(0, '-1', 0), **amp(30, 600, .85, 420), vel_amp=.5, voice_mode='Poly',
    flt_a_cut=1700, flt_a_res=.1, flt_key=.55, **fenv(25, 800, .6, 400, .14), **chorus('Ensemble', .42, .55, .5), **hall(.22, 4.2, .75, 28, 380, .4), **eq(-6, 130, 0, 0.8, 2600), **drive(.5, .2, -12), **wide(),
    lfo1=lfo('Wander', hz=.3, to=dict(flt_a_cut='x1.2', wt_morph='+.1')), lfo2=vib(5.2, 7, .7),
    vel=dict(flt_a_cut='x1.9', amp_a='x.4'), mw=dict(flt_a_cut='x2', v2_bbd_rate=1.8), at=dict(flt_a_cut='x2', wt_pwm=.7),
    xy=(('LIGHT', dict(flt_a_cut='x1.9')), ('SKY', dict(verb_mix=.36))),
    macros=[('LIGHT', dict(flt_a_cut=6500)), ('COLOUR', dict(wt_morph=.05, wt_pwm=.6)), ('MELT', dict(amp_a=320, amp_r=2200)), ('SKY', dict(verb_mix=.42, verb_decay=9)),
            ('SHIMMER', dict(wt_pwm_rate=3, v2_bbd_rate=1.6, v2_bbd_depth=.9)), ('HEAT', dict(tube_drive=.64, tube_mix=1)), ('BODY', dict(sub1_level=.32, ott_low=-1)), ('WIDTH', dict(haas_width=.7, v2_bbd_mix=.75, ott_high=6))])

preset('Steel Voice', C, 'Cinematic|Electric|Sustained|Intense', 'Electric sustain on the edge of feedback, tamed into a singing line. Mod wheel leans into the amp.',
    wt_table='Basics - Saw Squeeze', wt_morph=.3, wt_level=.8, wt_drift=.2, **mono(60), **amp(8, 900, .9, 260), vel_amp=.75,
    flt_a_cut=1800, flt_a_res=.12, flt_key=.5, flt_drive=.3, **fenv(6, 600, .5, 300, .12), **hall(.18, 3.4, .65, 25, 400, .45), **eq(-6, 150, 0, -2, 3200), **drive(.6, .75, -11, .15), **chorus('Mode I', .14, .4, .35), **tape(0, 0, 0, 0, 4), pre_tilt=1.5, post_tilt=-3, post_pivot=2200,
    lfo1=lfo('Wander', hz=.6, to=dict(flt_a_cut='x1.15', wt_morph='+.1')), lfo2=vib(5.5, 12, .8),
    vel=dict(flt_a_cut='x1.8', tube_drive='+.1'), mw=dict(tube_drive='+.16', vhs_wow=.18), at=dict(flt_a_cut='x1.9', flt_a_res='+.15'),
    xy=(('TONE', dict(flt_a_cut='x1.8')), ('AMP', dict(tube_drive='+.14'))),
    macros=[('TONE', dict(flt_a_cut=5200, post_tilt=-1)), ('PICKUP', dict(wt_morph=.9, ott_mid=-2.5, ott_hix=2200)), ('SUSTAIN', dict(amp_a=90, amp_r=1400, glide=180)), ('HALL', dict(verb_mix=.36, verb_decay=6)),
            ('VIBRATO', dict(vhs_wow=.4, lfo2_rate=6.4, wt_pwm=.35)), ('AMP', dict(tube_drive=.82)), ('WAH', dict(flt_a_res=.5, flt_a_cut='x.6')), ('DOUBLE', dict(v2_bbd_mix=.65, wt_drift=.8))])


# ================================================================================================= DRONES
C = 'Cine Drone'

preset('Event Horizon', C, 'Cinematic|Drone|Deep|Evolving', 'A slow gravity well under the scene. Partials drift in and out of alignment over half a minute; nothing repeats.',
    wt_table='Basics - Saw Morph 01', wt_morph=.6, wt_level=.6, wt_drift=.6, wt_pwm=.3, wt_pwm_rate=.09, **sub(0, '-1', 0), drone_on='On', drone_level=.2, drone_oct='-1', drone_tone=.45, drone_motion=.7, drone_spread=.6, drone_attack=1.2, drone_release=2.2, **amp(900, 2000, .9, 2200), vel_amp=.45,
    flt_a_cut=1300, flt_a_res=.2, flt_key=.35, flt_drive=.25, **hall(.18, 6, .9, 30, 140, .4), **eq(-5, 75, 0, 5, 1800), **chorus('Mode II', .3, .25, .5), **drive(.5, .3, -11), **wide(),
    lfo1=lfo('Wander', hz=.07, to=dict(flt_a_cut='x1.8', wt_morph='+.2')), lfo2=lfo('Sine', hz=.031, to=dict(wt_pwm='+.25', drone_tone='+.25')), lfo3=lfo('Wander', hz=.23, to=dict(flt_a_res='+.1', flt_a_cut='x1.2')),
    vel=dict(flt_a_cut='x1.6', amp_a='x.5'), mw=dict(flt_a_cut='x3', drone_tone='+.3'), at=dict(tube_mix=.8, flt_a_cut='x1.8'),
    xy=(('LIGHT', dict(flt_a_cut='x2.4')), ('VOID', dict(verb_mix=.36))),
    macros=[('LIGHT', dict(flt_a_cut=6000)), ('LENSING', dict(wt_morph=.15, wt_pwm=.9, drone_tone=.9)), ('APPROACH', dict(amp_a=4000, drone_attack=6, amp_r=6000)), ('VOID', dict(verb_mix=.5, verb_decay=18)),
            ('ORBIT', dict(lfo1_rate=.5, drone_motion=1, lfo3_rate=1)), ('FRICTION', dict(tube_drive=.66, tube_mix=1)), ('MASS', dict(sub1_level=.25, drone_level=.4)), ('WIDTH', dict(haas_width=.6, v2_bbd_mix=.65, ott_high=9, wt_drift=1))])

preset('Arctic Shelf', C, 'Cinematic|Drone|Icy|High', 'Ice under strain. Glass partials and wind high above the keyboard, with slow fractures of light.',
    wt_table='Metallic - Bell 02', wt_morph=.5, wt_level=.68, wt_drift=.5, wt_pwm=.2, wt_pwm_rate=.12, wt_oct='+1', **fm('1.5', .12, .06, 3, 0, .5, 2), **sub(0, '-1', 0), **amp(1100, 1500, .9, 2600), vel_amp=.45,
    flt_a_cut=2600, flt_a_res=.12, flt_key=.2, **hall(.25, 7, .9, 40, 380, .3), **eq(-6, 110, 0, 2, 3000), **chorus('Ensemble', .4, .25, .5), **wide(),
    noise_on='On', noise_hiss=.18, noise_tone=.7, noise_dyn=.95,
    lfo1=lfo('Wander', hz=.11, to=dict(wt_morph='+.04', fm_index='+.06')), lfo2=lfo('Wander', hz=.19, to=dict(flt_a_cut='x1.6', noise_tone='+.15')), lfo3=lfo('Sine', hz=.045, to=dict(noise_hiss='+.08')),
    vel=dict(fm_index='+.1', amp_a='x.5'), mw=dict(noise_hiss='+.2', flt_a_cut='x1.8'), at=dict(fm_index='+.16', flt_a_cut='x1.6'),
    xy=(('SHEEN', dict(flt_a_cut='x2')), ('WIND', dict(noise_hiss='+.2'))),
    macros=[('SHEEN', dict(flt_a_cut=6500)), ('FRACTURE', dict(fm_index=.45, fm_fine=24)), ('FREEZE', dict(amp_a=4500, amp_r=7000)), ('TUNDRA', dict(verb_mix=.48, verb_decay=16)),
            ('CREEP', dict(lfo1_rate=.5, lfo2_rate=.6, lfo3_rate=.4, wt_level=.8, fm_index='+.06', v2_bbd_rate=1.2)), ('WIND', dict(noise_hiss=.38)), ('DEEP ICE', dict(sub1_level=.22, flt_a_cut='x.4')), ('WIDTH', dict(haas_width=.7, wt_drift=1, v2_bbd_mix=.75, ott_high=7))])

preset('Machine Prayer', C, 'Cinematic|Drone|Mechanical|Pulse', 'Something large is running in the next room. Tempo-locked machinery inside a held tone, from barely-there to overwhelming.',
    wt_table='Basics - Saw Morph 01', wt_morph=.5, wt_level=.7, wt_drift=.4, wt_pwm=.3, wt_pwm_rate=.2, **fm('1/2', .18, 0, 1, .1, .3), **amp(500, 1500, .9, 1600), vel_amp=.45,
    flt_a_cut=1700, flt_a_res=.25, flt_key=.4, flt_drive=.3, **res('Plate', .18, 2.5, .4, .0, .5, .2), **hall(.16, 5, .85, 25, 140, .45), **eq(-5, 80, 0, 5, 1800), **drive(.55, .4, -11), **chorus('Mode I', .25, .3, .5), **wide(),
    lfo1=lfo('Pump', div='1/4', to=dict(wt_level='+.12', flt_a_cut='x1.5'), smooth=.12), lfo2=lfo('Stairs', div='1 bar', to=dict(fm_index='+.1', flt_a_cut='x1.3'), smooth=.25), lfo3=lfo('Wander', hz=.13, to=dict(wt_morph='+.25', flt_a_res='+.1')),
    vel=dict(flt_a_cut='x1.7', amp_a='x.4'), mw=dict(fm_index='+.22', flt_a_cut='x1.7'), at=dict(tube_mix=.9, flt_a_cut='x1.6'),
    xy=(('LOAD', dict(fm_index='+.15')), ('HALL', dict(verb_mix=.34))),
    macros=[('OPEN', dict(flt_a_cut=7000)), ('LOAD', dict(fm_index=.5)), ('SPIN UP', dict(amp_a=4000, amp_r=4500)), ('FACTORY', dict(verb_mix=.5, verb_decay=12)),
            ('PISTONS', dict(flt_a_res=.6, lfo3_rate=1)), ('OVERHEAT', dict(tube_drive=.72, tube_mix=1)), ('STEEL', dict(res_mix=.5, res_bright=.65)), ('WIDTH', dict(haas_width=.65, v2_bbd_mix=.65, ott_high=7))])

preset('Dust Cathedral', C, 'Cinematic|Granular|Cloud|Sacred', 'A choir dissolved into grains and left hanging in the rafters. The wheel trades voices for cloud.',
    wt_table='Vocal - Voxus', wt_morph=.3, wt_level=.9, wt_drift=.5, wt_pwm=.15, wt_pwm_rate=.2, **sub(0, '-1', 0), **amp(120, 1500, .95, 2400), vel_amp=.45,
    flt_a_cut=2600, flt_a_res=.08, flt_key=.55, gran_on='On', gran_size=170, gran_density=14, gran_pitch=0, gran_stretch=.8, gran_spray=.35, gran_reverse=.25, gran_mix=.34, **hall(.2, 7, .9, 35, 280, .38), **eq(-5, 110, 0, 1, 2600), **chorus('Ensemble', .3, .35, .45), **wide(),
    lfo1=lfo('Wander', hz=.12, to=dict(wt_morph='+.1', flt_a_cut='x1.3')), lfo2=lfo('Sine', hz=.06, to=dict(gran_spray='+.2', gran_size='x1.5')),
    vel=dict(flt_a_cut='x3.4', amp_a='x.5'), mw=dict(gran_mix=.7, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', wt_morph='+.25'),
    xy=(('VOICES', dict(wt_morph='+.3')), ('DUST', dict(gran_mix=.6))),
    macros=[('LIGHT', dict(flt_a_cut=8500, ott_high=4)), ('VOWEL', dict(wt_morph=.9)), ('HANG', dict(amp_a=3500, amp_r=7000)), ('RAFTERS', dict(verb_mix=.52, verb_decay=18)),
            ('SCATTER', dict(gran_spray=.95, gran_density=45, gran_mix=.6, gran_size=90)), ('DUST', dict(gran_mix=.8, gran_size=60)), ('CRYPT', dict(sub1_level=.22, flt_a_cut='x.5', ott_low=-4)), ('WIDTH', dict(haas_width=.7, v2_bbd_mix=.65, ott_high=5))])

preset('Tension Wire', C, 'Cinematic|Suspense|Strings|Unstable', 'High strings that refuse to resolve. Tremor, drift and quarter-tone pressure; one note is enough to hold the room.',
    wt_table='Instruments - ST Cello Solo', wt_morph=.5, wt_level=.75, wt_drift=.8, wt_pwm=.2, wt_pwm_rate=1.1, wt_oct='+1', **amp(600, 1500, .9, 1100), vel_amp=.45,
    flt_a_cut=1900, flt_a_res=.14, flt_key=.3, form_on='On', form_body=.4, form_mix=.18, form_vowel=1.2, form_res=.3, **hall(.22, 5, .8, 30, 350, .42), **eq(-6, 130, 0, 2, 3000), **chorus('Ensemble', .35, .8, .45), **drive(.5, .3, -11), **wide(),
    lfo1=lfo('Sine', hz=7.8, to=dict(wt_level='+.14'), smooth=.2), lfo2=lfo('Wander', hz=.5, to=dict(flt_a_cut='x1.4', wt_morph='+.1', lfo1_rate='x1.3')), lfo3=lfo('Wander', hz=.31, to=dict(wt_fine='+9')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(wt_fine='+45', flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', tube_mix=.8),
    xy=(('GLARE', dict(flt_a_cut='x1.9')), ('HALL', dict(verb_mix=.34))),
    macros=[('GLARE', dict(flt_a_cut=6000)), ('STRING', dict(wt_morph=.95)), ('CREEP', dict(amp_a=4000, amp_r=3500)), ('HALL', dict(verb_mix=.4, verb_decay=10)),
            ('TREMOR', dict(lfo1_rate=13, wt_pwm=.7, wt_pwm_rate=5)), ('SCRAPE', dict(tube_drive=.68, tube_mix=1)), ('QUARTER', dict(wt_fine=50, v2_bbd_mix=.6)), ('WIDTH', dict(haas_width=.7, ott_high=6, v2_bbd_mix=.65))])


# ================================================================================================= IMPACTS
C = 'Cine Impact'

preset('Titan Braam', C, 'Cinematic|Braam|Trailer|Huge', 'The trailer brass, rebuilt clean: focused low octave, growling mid, no mud. Short or long, it always lands.',
    wt_table='Basics - Saw Dual 01', wt_morph=.15, wt_level=.8, wt_drift=.6, wt_pwm=.25, wt_pwm_rate=.6, **sub(.2, '0', .7, .1, '-1', .1), **amp(12, 2600, .55, 900), vel_amp=.5,
    flt_a_cut=700, flt_a_res=.16, flt_key=.4, flt_drive=.4, **fenv(90, 2600, .25, 900, .42), **chorus('Ensemble', .25, .4, .4), **hall(.2, 4.5, .85, 20, 220, .45), **eq(-3, 75, -1, 4, 1800, .15), **drive(.55, .5, -11), **wide(), mono_freq=180,
    lfo1=lfo('Wander', hz=.5, to=dict(flt_a_cut='x1.15', wt_morph='+.08')),
    vel=dict(flt_a_cut='x2', fenv_a='x.5'), mw=dict(flt_a_cut='x2.6', tube_drive='+.1'), at=dict(flt_a_cut='x1.9', tube_mix=.95),
    xy=(('ROAR', dict(flt_a_cut='x2.2')), ('HALL', dict(verb_mix=.34))),
    macros=[('ROAR', dict(flt_a_cut=2200)), ('DETUNE', dict(wt_morph=.5, wt_drift=1)), ('LENGTH', dict(amp_s=.95, fenv_d=7000, amp_r=2600)), ('ARENA', dict(verb_mix=.38, verb_decay=9)),
            ('GROWL', dict(flt_a_res=.5, wt_pwm_rate=6, wt_pwm=.6)), ('OVERLOAD', dict(tube_drive=.7, tube_mix=.9)), ('SUB', dict(sub2_level=.35)), ('WIDTH', dict(haas_width=.6, v2_bbd_mix=.6, ott_high=6))])

preset('Fall of Giants', C, 'Cinematic|Downer|Sub Drop|Collapse', 'A struck chord whose ground gives way beneath it. Pitch falls a full octave over four seconds while the tail holds on.',
    wt_morph=.2, wt_level=.7, wt_drift=.45, wt_pwm=.2, wt_pwm_rate=.3, **fm('1', .16, .34, .5, 0, .3), **amp(4, 4200, .35, 1800), vel_amp=.7,
    flt_a_cut=900, flt_a_res=.14, flt_key=.35, flt_drive=.35, **fenv(2, 1700, .08, 1200, .45), **hall(.25, 7, .95, 15, 200, .45), **eq(-1, 65, -1, 3, 1800, .15), **drive(.62, .8, -11), **chorus('Mode I', .25, .3, .5), **wide(), mono_freq=180,
    lfo1=lfo('Saw', hz=.25, to=dict(wt_semi=-12), mode='One-shot', uni=True, warp=0), lfo2=lfo('Wander', hz=.6, to=dict(flt_a_cut='x1.2')),
    vel=dict(flt_a_cut='x2', fm_env='+.15'), mw=dict(flt_a_cut='x2.4', fm_index='+.15'), at=dict(tube_mix=.9, flt_a_cut='x1.7'),
    xy=(('SHATTER', dict(fm_env='+.25')), ('CANYON', dict(verb_mix=.4))),
    macros=[('IMPACT', dict(flt_a_cut=2400)), ('SHATTER', dict(fm_index=.34, fm_env=.6)), ('LENGTH', dict(amp_d=9000, amp_s=.6, amp_r=5000)), ('CANYON', dict(verb_mix=.44, verb_decay=14)),
            ('RUMBLE', dict(wt_pwm=.9, wt_pwm_rate=6, flt_a_cut='x1.3')), ('RUPTURE', dict(tube_drive=.74, tube_mix=1)), ('GROUND', dict(ott_low=4, ott_lox=95, flt_a_cut='x.7')), ('WIDTH', dict(haas_width=.6, v2_bbd_mix=.65, ott_high=6))])

preset('Drum of Ages', C, 'Cinematic|Percussion|Membrane|Ritual', 'A tuned drum the size of a room: skin, body and air. Plays low patterns, rolls and single punctuation.',
    wt_morph=0, wt_level=1, wt_drift=.1, **fm('3.5', .0, .32, .03, 0, .2), **sub(.08, '0', .0), **amp(2.5, 1700, 0, 600), vel_amp=.85,
    flt_a_cut=2200, flt_a_res=.04, flt_key=.3, **fenv(1, 120, .08, 120, .3), **res('Membrane', .34, 1.6, .5, .5, .1, .2), **hall(.2, 3, .8, 14, 180, .5), **eq(-1, 60, -1, 2, 2000), **drive(.74, 1, -10), mono_freq=180, **chorus('Mode I', 0, .4, .4),
    noise_on='On', noise_hiss=0, noise_tone=.4, noise_dyn=1,
    lfo1=lfo('Ramp Down', hz=9, to=dict(wt_semi=7), mode='One-shot', uni=True), lfo2=lfo('Wander', hz=.6, to=dict(res_pos='+.06')),
    vel=dict(fm_env='+.25', res_bright='+.25'), mw=dict(res_mix=.75, flt_a_cut='x2'), at=dict(res_mix='+.2', res_bright='+.4'),
    xy=(('SKIN', dict(res_bright='+.3')), ('CAVE', dict(verb_mix=.36))),
    macros=[('SKIN', dict(res_bright=.9, flt_a_cut=7000, fm_env=.6)), ('SHELL', dict(res_mix=.75)), ('RING', dict(amp_d=2800, res_decay=4, amp_r=1200)), ('CAVE', dict(verb_mix=.4, verb_decay=7)),
            ('BRUSH', dict(noise_hiss=.25, ott_high=5)), ('SPLIT', dict(tube_drive=.85, flt_a_cut=4500)), ('FLOOR', dict(sub1_level=.4, flt_a_cut='x.3')), ('STIFF', dict(res_stiff=1, res_tune=7, res_mix=.6))])

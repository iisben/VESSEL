"""Fifty witch house and darkwave presets: basses, leads, pads, keys, plucks, voices and drones."""
from dsl import preset, lfo
from cinematic import eq, chorus, hall, amp, fenv, tape, drive, wide, sub, fm, res, vib, mono, dry


def crush(bits=12, rate=22050, mix=.0, post=.35, pre=.3): return dict(crush_on='On', crush_bits=bits, crush_rate=rate, crush_mix=mix, crush_post=post, crush_pre=pre)


def gate(div='1/16', to=None, warp=-.2, smooth=.05): return lfo('Ramp Down', div=div, to=to, uni=True, warp=warp, smooth=smooth)


# ================================================================================================= BASSES
C = 'Dark Bass'

preset('Black Mass', C, 'Witch House|Sub|Slow|Gliding', 'The long, tuned boom under everything slow. Pitch drops into the note, sustains clean, glides when played legato.',
    wt_table='Basics - Sine Soft', wt_level=1, wt_drift=0, **sub(.0, '0', 0), **mono(90), **amp(3, 2600, .35, 420), vel_amp=.85,
    flt_a_cut=1800, flt_a_res=.02, flt_key=.4, **dry(0), **eq(0, 60, -1, 3, 1200), **drive(.6, .8, -10), mono_freq=250,
    lfo1=lfo('Ramp Down', hz=7, to=dict(wt_semi=10), mode='One-shot', uni=True, warp=-.35), lfo2=lfo('Wander', hz=.3, to=dict(tube_drive='+.02')),
    vel=dict(tube_drive='+.1', flt_a_cut='x1.6'), mw=dict(tube_drive='+.2', flt_a_cut='x1.8'), at=dict(tube_drive='+.18', flt_a_res='+.2'),
    xy=(('GRIT', dict(tube_drive='+.16')), ('TONE', dict(flt_a_cut='x2'))),
    macros=[('TONE', dict(tube_bias=.95, ott_high=11, ott_mid=2)), ('KNOCK', dict(fm_env=.5)), ('LENGTH', dict(amp_s=.95, amp_r=1400)), ('HAUNT', dict(verb_mix=.22, verb_decay=4)),
            ('TREMOR', dict(wt_pwm=.8, wt_pwm_rate=5)), ('BLOWN', dict(tube_drive=.95)), ('ABYSS', dict(sub2_level=.45, flt_a_cut=300)), ('STATIC', dict(noise_hiss=.2, crush_mix=.4))],
    noise_on='On', noise_hiss=0, noise_dyn=1, noise_tone=.3, **fm('2', 0, 0, .05), **crush(7, 9000, 0))

preset('Cold Sequence', C, 'Darkwave|Sequence|Tight|Analog', 'Eighth notes in a concrete room. Dry, punchy pulse bass with a filter that talks; the spine of a darkwave track.',
    wt_morph=.43, wt_pw=.16, wt_level=1, wt_drift=.1, wt_pwm=.08, wt_pwm_rate=.3, voice_mode='Mono', glide=0, **amp(1.5, 420, .45, 80), vel_amp=.7,
    flt_a_cut=780, flt_a_res=.36, flt_key=.5, flt_drive=.3, **fenv(1, 170, .2, 90, .4), **dry(.05), **eq(0, 75, -1, 3, 1800), **drive(.58, .7, -11), **chorus('Mode I', .0, .5, .4), mono_freq=220,
    lfo1=lfo('Sine', hz=.12, to=dict(flt_a_cut='x1.25')),
    vel=dict(flt_a_cut='x1.8', fenv_d='x1.5'), mw=dict(flt_a_cut='x2.8', flt_a_res='+.12'), at=dict(tube_mix=.9, flt_a_cut='x1.7'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('ACID', dict(flt_a_res='+.3'))),
    macros=[('OPEN', dict(flt_a_cut=2600)), ('PULSE', dict(wt_pw=.46, wt_pwm=.5)), ('DECAY', dict(fenv_d=900, fenv_s=.4, amp_s=.65)), ('ROOM', dict(verb_mix=.22, verb_decay=2.5)),
            ('BITE', dict(flt_a_res=.72, flt_env=.5)), ('DRIVE', dict(tube_drive=.74, tube_mix=1)), ('WEIGHT', dict(ott_low=4, ott_lox=95, flt_a_cut='x.85')), ('CHORUS', dict(v2_bbd_mix=.65, ott_high=6))])

preset('Chorus Grave', C, 'Darkwave|Post-Punk|Picked|Chorused', 'A picked bass through a cheap chorus and a small amp, high on the neck. Carries the melody while the guitar hides.',
    wt_morph=.43, wt_pw=.24, wt_level=1, wt_drift=.04, **sub(0, '0', .1), voice_mode='Mono', glide=18, **amp(3, 1800, .45, 130), vel_amp=.9,
    flt_a_cut=950, flt_a_res=.06, flt_key=.55, flt_drive=.25, **fenv(1, 260, .25, 150, .3), **res('String', .2, 1.8, .55, .22, .3, .6, .06, .12), **chorus('Mode II', .45, .75, .55), **hall(.08, 1.8, .4, 12, 420, .5), **eq(-2.5, 110, 1, 3, 1800), **drive(.6, .7, -11), mono_freq=180,
    lfo1=lfo('Wander', hz=.4, to=dict(wt_pw='+.04', flt_a_cut='x1.1')),
    vel=dict(flt_a_cut='x1.9', res_bright='+.2'), mw=dict(v2_bbd_mix=.85, flt_a_cut='x3.6'), at=dict(tube_drive='+.12', flt_a_cut='x2.2'),
    xy=(('PICK', dict(flt_a_cut='x1.9')), ('ROOM', dict(verb_mix=.22))),
    macros=[('PICK', dict(flt_a_cut=4500, res_bright=.8)), ('NECK', dict(res_pos=.32, res_mix=.5, wt_pw=.44)), ('SUSTAIN', dict(amp_s=.75, amp_r=420)), ('ROOM', dict(verb_mix=.26, verb_decay=3.5)),
            ('WARBLE', dict(v2_bbd_rate=3.5, v2_bbd_depth=1, v2_bbd_mix=.8, ott_high=5)), ('AMP', dict(tube_drive=.78, tube_mix=1)), ('LOW', dict(sub1_level=.4, flt_a_cut='x.7')), ('MUTE', dict(amp_s=.22, amp_d=520, flt_a_cut='x.7'))])

preset('Coffin Nail', C, 'Darkwave|EBM|Hard|Resonant', 'Hard, short and wired to the kick. A resonant body hit with a metallic edge for relentless sixteenths.',
    wt_table='One Shots - BS Snappy', wt_morph=.12, wt_level=1, wt_drift=.02, **sub(.16, '0', 0), voice_mode='Mono', glide=0, **amp(1.5, 320, .45, 70), vel_amp=.6,
    flt_a_cut=700, flt_a_res=.34, flt_key=.45, flt_drive=.4, **fenv(1, 130, .1, 80, .42), **fm('5', .07, .3, .1, 0, .3), **dry(.04), **eq(0, 75, -1, 2, 1800), **drive(.64, .85, -11), mono_freq=220,
    lfo1=lfo('S&H', div='1/16', to=dict(flt_a_cut='x1.18'), smooth=.1),
    vel=dict(flt_a_cut='x1.9', fm_env='+.15'), mw=dict(flt_a_cut='x2.6', fm_index='+.14'), at=dict(tube_drive='+.12', flt_a_cut='x1.7'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('METAL', dict(fm_index='+.16'))),
    macros=[('OPEN', dict(flt_a_cut=2200)), ('METAL', dict(fm_index=.34, fm_env=.55)), ('LENGTH', dict(amp_s=.8, fenv_d=380)), ('BUNKER', dict(verb_mix=.22, verb_decay=2)),
            ('SCREAM', dict(flt_a_res=.64)), ('HAMMER', dict(tube_drive=.82, tube_mix=1)), ('WEIGHT', dict(sub1_level=.5)), ('GRIND', dict(crush_mix=.6, ott_high=4))], **crush(9, 11000, 0))

preset('Ritual Low', C, 'Witch House|Sludge|Heavy|Dark', 'Slow square sub dragged through a warm valve. Wide pulse, dark top, endless sustain: the low drone of a ritual.',
    wt_morph=.43, wt_pw=.5, wt_pwm=.3, wt_pwm_rate=.18, wt_level=.8, wt_drift=.02, form_on='On', form_vowel=3, form_mix=.4, form_res=.4, **sub(.24, '0', 0), **mono(160), **amp(12, 900, .95, 380), vel_amp=.5,
    flt_a_cut=620, flt_a_res=.14, flt_key=.5, flt_drive=.4, **fenv(8, 900, .6, 400, .16), **hall(.06, 3, .6, 15, 420, .55), **eq(0, 70, -1, 4, 1200), **drive(.55, .5, -11), **tape(.1, .04, .2, 0, .6), mono_freq=220,
    lfo1=lfo('Wander', hz=.18, to=dict(flt_a_cut='x1.35', form_vowel='+.4')),
    vel=dict(flt_a_cut='x1.8', flt_env='+.1'), mw=dict(flt_a_cut='x3', tube_drive='+.1'), at=dict(tube_drive='+.14', flt_a_cut='x1.7'),
    xy=(('OPEN', dict(flt_a_cut='x2.4')), ('ASH', dict(crush_mix=.4))),
    macros=[('OPEN', dict(flt_a_cut=2000)), ('THROAT', dict(form_vowel=.6, wt_pw=.2)), ('STAB', dict(amp_s=.55, amp_d=420, fenv_d=120, fenv_s=.1, flt_env=.36)), ('CRYPT', dict(verb_mix=.24, verb_decay=6)),
            ('SEASICK', dict(vhs_wow=.5, vhs_drift=.5, wt_pwm_rate=3, lfo1_rate=1.5)), ('FURNACE', dict(tube_drive=.8, tube_mix=1)), ('WEIGHT', dict(sub1_level=.55)), ('ASH', dict(crush_mix=.65, ott_high=8))], **crush(8, 12000, 0))

preset('Concrete Reese', C, 'Witch House|Reese|Detuned|Grinding', 'Phasing saws grinding in a stairwell. Movement in the mids, stillness in the sub.',
    wt_table='Digital - Phaser Saw', wt_morph=.3, wt_level=.85, wt_drift=.02, wt_pwm=.3, wt_pwm_rate=.31, **sub(.24, '0', 0), **mono(70), **amp(5, 900, .9, 180), vel_amp=.5,
    flt_a_cut=1900, flt_a_res=.16, flt_key=.5, flt_drive=.35, **fenv(4, 700, .5, 200, .14), **dry(.05), **eq(-1, 85, .5, 4, 1500), **drive(.56, .5, -11), **chorus('Mode II', .2, .3, .5), mono_freq=200,
    lfo1=lfo('Sine', hz=.21, to=dict(wt_morph='+.2', flt_a_cut='x1.3')), lfo2=lfo('Wander', hz=.5, to=dict(wt_pwm='+.15')),
    vel=dict(flt_a_cut='x1.7', flt_drive='+.2'), mw=dict(flt_a_cut='x2.4', wt_pwm_rate=2.4), at=dict(tube_drive='+.14', flt_a_cut='x1.5'),
    xy=(('OPEN', dict(flt_a_cut='x2.1')), ('GRIND', dict(wt_pwm=.8))),
    macros=[('OPEN', dict(flt_a_cut=4800)), ('DETUNE', dict(wt_morph=.9, wt_drift=.95)), ('STAB', dict(amp_s=.45, amp_d=500, fenv_d=180, fenv_s=.1)), ('STAIRWELL', dict(verb_mix=.22, verb_decay=3)),
            ('GRIND', dict(wt_pwm=1, wt_pwm_rate=3.5)), ('DRIVE', dict(tube_drive=.76, tube_mix=1)), ('ANCHOR', dict(sub1_level=.5)), ('WIDTH', dict(v2_bbd_mix=.8, v2_bbd_depth=.95, ott_high=9))])

preset('Opium Low', C, 'Darkwave|PWM|Warm|Hazy', 'Warm octave pulse bass in a haze. Round enough to carry a ballad, deep enough to fill the dark behind it.',
    wt_morph=.5, wt_pw=.46, wt_pwm=.45, wt_pwm_rate=.5, wt_level=.75, wt_drift=.02, **sub(.26, '0', .1), **mono(60), **amp(6, 900, .8, 220), vel_amp=.5,
    flt_a_cut=950, flt_a_res=.1, flt_key=.55, flt_drive=.2, **fenv(4, 520, .35, 250, .22), **dry(.07), **eq(0, 75, -1, 3, 1800), **drive(.5, .35, -11), **chorus('Ensemble', .22, .5, .45), mono_freq=180,
    lfo1=lfo('Wander', hz=.25, to=dict(flt_a_cut='x1.25')),
    vel=dict(flt_a_cut='x1.9', flt_env='+.08'), mw=dict(flt_a_cut='x2.4', wt_pwm_rate=2.4), at=dict(flt_a_cut='x2', tube_mix=.85),
    xy=(('OPEN', dict(flt_a_cut='x2.1')), ('HAZE', dict(v2_bbd_mix=.6))),
    macros=[('OPEN', dict(flt_a_cut=3000)), ('PULSE', dict(wt_pw=.2, wt_pwm=.8)), ('PLUCK', dict(amp_s=.5, amp_d=420, fenv_d=180, fenv_s=.05)), ('HAZE', dict(verb_mix=.24, verb_decay=4)),
            ('SWIRL', dict(wt_pwm_rate=3, v2_bbd_mix=.6)), ('VALVE', dict(tube_drive=.68, tube_mix=1)), ('WEIGHT', dict(sub1_level=.55)), ('SMOKE', dict(flt_a_cut=280))])

preset('Razor Vein', C, 'Darkwave|Acid|Resonant|Sliding', 'A sliding, squelching line with a blade in it. Accents come from velocity; the slide is always ready.',
    wt_table='Basics - Pulse Acid', wt_morph=.25, wt_level=1, wt_drift=.02, **sub(.22, '0', 0), **mono(45), **amp(1.5, 900, .55, 80), vel_amp=.55,
    flt_a_cut=520, flt_a_res=.5, flt_key=.35, flt_drive=.45, **fenv(1, 260, .16, 120, .5), **dry(.05), **eq(1, 75, -1, 0, 1800), **drive(.64, .85, -12), mono_freq=220,
    lfo1=lfo('Triangle', div='4 bar', to=dict(flt_a_cut='x1.6')),
    vel=dict(flt_env='+.22', fenv_d='x1.7'), mw=dict(flt_a_cut='x3', flt_a_res='+.1'), at=dict(tube_drive='+.14', flt_a_cut='x1.8'),
    xy=(('OPEN', dict(flt_a_cut='x2.6')), ('DECAY', dict(fenv_d='x2.4'))),
    macros=[('OPEN', dict(flt_a_cut=1900)), ('WAVE', dict(wt_morph=.85)), ('DECAY', dict(fenv_d=900, fenv_s=.3)), ('ROOM', dict(verb_mix=.22, verb_decay=2.5)),
            ('SQUELCH', dict(flt_a_res=.68, flt_env=.6)), ('FUZZ', dict(tube_drive=.84)), ('WEIGHT', dict(sub1_level=.5)), ('GRIT', dict(crush_mix=.7, crush_bits=6, ott_high=6))], **crush(9, 12000, 0))

preset('Tar Pit', C, 'Witch House|Distorted|Slow|Thick', 'Thick, slow, distorted, and still in tune. Crushed mids over a protected sub, for tracks under seventy beats per minute.',
    wt_table='Basics - Saw Squeeze', wt_morph=.3, wt_level=.9, wt_drift=.02, **sub(.4, '0', 0), **mono(140), **amp(6, 1200, .85, 320), vel_amp=.75,
    flt_a_cut=1150, flt_a_res=.2, flt_key=.45, flt_drive=.45, **fenv(6, 900, .4, 350, .2), **hall(.05, 2.4, .5, 12, 450, .55), **eq(.5, 80, 2.5, 3, 1400), **drive(.66, .8, -12), mono_freq=240, **tape(.06, 0, .12, 0, .5), **crush(8, 14000, .25, .5),
    lfo1=lfo('Wander', hz=.22, to=dict(flt_a_cut='x1.35')),
    vel=dict(flt_a_cut='x2.2', tube_drive='+.06'), mw=dict(flt_a_cut='x3.6', crush_mix=.75), at=dict(tube_drive='+.14', flt_a_cut='x1.6'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('DECAY', dict(crush_mix=.6))),
    macros=[('OPEN', dict(flt_a_cut=4500, ott_high=6)), ('SNARL', dict(wt_morph=.95, flt_a_res=.4)), ('STAB', dict(amp_s=.4, amp_d=500, fenv_d=200)), ('PIT', dict(verb_mix=.22, verb_decay=5)),
            ('DRAG', dict(vhs_wow=.5, vhs_drift=.6, glide=420, wt_pwm=.6, wt_pwm_rate=1.5)), ('MELT', dict(tube_drive=.88)), ('SUB', dict(sub1_level=.7)), ('ROT', dict(crush_bits=5, crush_rate=6000, crush_mix=.6))])

preset('Cassette Bass', C, 'Darkwave|Minimal|Lo-Fi|Warm', 'Minimal-wave bass from a bedroom four-track: mellow reedy body, a little hiss, a little wobble, a lot of charm.',
    wt_table='Basics - Triangle Saw', wt_morph=.6, wt_level=1, wt_drift=.02, **sub(0, '0', .2), voice_mode='Mono', glide=12, **amp(2, 700, .5, 120), vel_amp=.75,
    flt_a_cut=1000, flt_a_res=.18, flt_key=.45, flt_drive=.2, **fenv(1, 220, .2, 120, .28), **dry(.04), **eq(-1.5, 85, 1.5, 2, 1600), **drive(.6, .8, -10), **tape(.12, .1, .2, .3, .7), mono_freq=200,
    noise_on='On', noise_hiss=.06, noise_tone=.4, noise_dyn=1,
    lfo1=lfo('Wander', hz=.3, to=dict(flt_a_cut='x1.15')),
    vel=dict(flt_a_cut='x1.9', fenv_d='x1.4'), mw=dict(vhs_wow=.45, flt_a_cut='x1.8'), at=dict(tube_mix=1, flt_a_cut='x1.8'),
    xy=(('TONE', dict(flt_a_cut='x2')), ('WEAR', dict(vhs_age=.6, vhs_wow='+.15'))),
    macros=[('TONE', dict(flt_a_cut=4000)), ('REED', dict(wt_morph=1, flt_a_res=.5, ott_mid=5)), ('LENGTH', dict(amp_s=.8, fenv_d=700)), ('BEDROOM', dict(verb_mix=.2, verb_decay=2)),
            ('WOBBLE', dict(vhs_wow=.6, vhs_flutter=.5, vhs_rate=2.2, wt_pwm=.4)), ('PREAMP', dict(tube_drive=.74, tube_mix=1)), ('WEIGHT', dict(sub1_level=.4, flt_a_cut='x.8')), ('HISS', dict(noise_hiss=.25, vhs_age=.6))])

preset('Iron Lung', C, 'Darkwave|FM|Metallic|Mechanical', 'Metallic bass with a pressed-steel attack. Ratio and index live on the macros, so it goes from rubber to railway.',
    wt_morph=0, wt_level=.9, wt_drift=.02, **fm('2', .3, .26, .2, .08, .3), **sub(.2, '0', 0), voice_mode='Mono', glide=0, **amp(2, 700, .55, 110), vel_amp=.55,
    flt_a_cut=3200, flt_a_res=.06, flt_key=.45, flt_drive=.25, **fenv(1, 220, .3, 120, .14), **dry(.05), **eq(1, 75, -1, 1, 2000), **drive(.52, .45, -11), mono_freq=220,
    lfo1=lfo('Wander', hz=.4, to=dict(fm_index='+.04')),
    vel=dict(fm_env='+.18', fm_index='+.06'), mw=dict(fm_index='+.2', flt_a_cut='x1.5'), at=dict(fm_feedback='+.35', fm_index='+.1'),
    xy=(('PRESSURE', dict(fm_index='+.14')), ('EDGE', dict(fm_feedback='+.4'))),
    macros=[('PRESSURE', dict(fm_index=.55)), ('RAIL', dict(fm_feedback=.7)), ('LENGTH', dict(amp_s=.95, fm_decay=.9, amp_r=350)), ('SHED', dict(verb_mix=.22, verb_decay=2.6)),
            ('JOLT', dict(fm_env=.6, fm_fine=22)), ('DRIVE', dict(tube_drive=.76, tube_mix=1)), ('WEIGHT', dict(sub1_level=.55)), ('RUBBER', dict(flt_a_cut=360, fm_env=.1))])


# ================================================================================================= LEADS
C = 'Dark Lead'

preset('Hex Saw', C, 'Witch House|Supersaw|Wide|Bleak', 'The bleak anthem lead: a wide, detuned saw wall an octave too slow. Play it in fifths and turn the lights off.',
    wt_table='Basics - Saw Dual 01', wt_morph=.08, wt_level=.75, wt_drift=.75, wt_pwm=.18, wt_pwm_rate=.6, **amp(12, 900, .85, 420), vel_amp=.5,
    flt_a_cut=2200, flt_a_res=.12, flt_key=.5, flt_drive=.25, **fenv(6, 800, .6, 400, .14), **chorus('Ensemble', .45, .7, .55), **hall(.2, 3.6, .7, 24, 380, .42), **eq(-7, 150, 0, 0, 2800), **drive(.55, .4, -11), **wide(),
    lfo1=lfo('Wander', hz=.35, to=dict(flt_a_cut='x1.2')), lfo2=vib(5.4, 7, .6),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(flt_a_cut='x1.8', v2_bbd_rate=2.2), at=dict(flt_a_cut='x1.9', tube_mix=.85),
    xy=(('BLEACH', dict(flt_a_cut='x1.9')), ('TOMB', dict(verb_mix=.34))),
    macros=[('BLEACH', dict(flt_a_cut=7500)), ('DETUNE', dict(wt_morph=.5, wt_drift=1)), ('DRAG', dict(amp_a=260, amp_r=2200)), ('TOMB', dict(verb_mix=.4, verb_decay=8)),
            ('SWARM', dict(wt_pwm=.95, wt_pwm_rate=3.5)), ('BURN', dict(tube_drive=.74, tube_mix=1)), ('ASH', dict(crush_mix=.5)), ('SHROUD', dict(flt_a_cut=700))], **crush(9, 14000, 0))

preset('Neon Grave', C, 'Darkwave|Analog|Melodic|Wet', 'Melodic analogue lead for rain on a windscreen. Late vibrato, soft portamento, chorus on the edge of too much.',
    wt_morph=.29, wt_level=.8, wt_drift=.3, wt_pwm=.15, wt_pwm_rate=.8, **sub(.24, '-1', .9), **mono(65), **amp(6, 700, .8, 300), vel_amp=.5,
    flt_a_cut=1700, flt_a_res=.18, flt_key=.55, flt_drive=.2, **fenv(4, 600, .5, 300, .2), **chorus('Mode II', .42, .7, .5), **hall(.2, 3.4, .65, 28, 380, .42), **eq(-4.5, 140, 0, .5, 2800), **drive(.5, .35, -11), **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Wander', hz=.4, to=dict(flt_a_cut='x1.15')), lfo2=vib(5.5, 10, .6),
    vel=dict(flt_a_cut='x1.9', flt_env='+.06'), mw=dict(vhs_wow=.2, flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', tube_mix=.8),
    xy=(('NEON', dict(flt_a_cut='x1.9')), ('RAIN', dict(verb_mix=.34))),
    macros=[('NEON', dict(flt_a_cut=6500)), ('HOLLOW', dict(wt_morph=.43, wt_pwm=.02, sub1_shape=.2)), ('SLIDE', dict(glide=260, amp_a=90, amp_r=900)), ('RAIN', dict(verb_mix=.38, verb_decay=7)),
            ('VIBRATO', dict(vhs_wow=.4, lfo2_rate=6.4, v2_bbd_mix=.65)), ('HEAT', dict(tube_drive=.7, tube_mix=1)), ('BODY', dict(sub1_level=.6)), ('NIGHT', dict(flt_a_cut=600, flt_a_res=.35))])

preset('Widow', C, 'Darkwave|Square|Thin|Elegant', 'A thin, elegant pulse in mourning dress. Cuts with width, not volume, and wavers when held.',
    wt_morph=.43, wt_pw=.2, wt_pwm=.1, wt_pwm_rate=.9, wt_level=.8, wt_drift=.25, **mono(40), **amp(5, 600, .8, 260), vel_amp=.5,
    flt_a_cut=2000, flt_a_res=.14, flt_key=.5, **fenv(3, 500, .55, 260, .14), **chorus('Mode I', .35, .8, .5), **hall(.2, 3.2, .65, 26, 400, .42), **eq(-7, 160, 0, 1, 2800), **drive(.48, .25, -11), **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Sine', hz=.3, to=dict(wt_pw='+.03')), lfo2=vib(5.2, 8, .5),
    vel=dict(flt_a_cut='x1.8', wt_pwm='+.15'), mw=dict(vhs_wow=.2, flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', wt_pw='+.14'),
    xy=(('LACE', dict(wt_pw='+.2')), ('VEIL', dict(verb_mix=.34))),
    macros=[('SHARPEN', dict(flt_a_cut=7000)), ('LACE', dict(wt_pw=.46)), ('SLIDE', dict(glide=220, amp_a=110, amp_r=800)), ('VEIL', dict(verb_mix=.38, verb_decay=7)),
            ('WAVER', dict(vhs_wow=.4, wt_pwm=.85, wt_pwm_rate=3)), ('VENOM', dict(tube_drive=.74, tube_mix=1)), ('SILK', dict(flt_a_cut=800)), ('DOUBLE', dict(v2_bbd_mix=.75, wt_drift=.8, v2_bbd_depth=.9))])

preset('Siren Song', C, 'Witch House|Glide|Hypnotic|Mono', 'A long-gliding siren for two-note hooks. Pitch leans, the filter moans, and the wheel turns it to warning.',
    wt_table='Basics - Saw Mellow', wt_morph=.5, wt_level=.85, wt_drift=.15, **mono(260), **amp(25, 500, .9, 420), vel_amp=.5,
    flt_a_cut=900, flt_a_res=.36, flt_key=.6, flt_drive=.25, **fenv(90, 900, .6, 420, .16), **chorus('Mode II', .3, .5, .5), **hall(.22, 4.4, .75, 30, 380, .42), **eq(-6, 140, 0, 2, 2800), **drive(.52, .4, -11), **tape(.05, 0, .1, 0, 3.5),
    lfo1=lfo('Sine', hz=5, to=dict(wt_fine='+12', flt_a_cut='x1.08'), mode='Retrig', fade=.8), lfo2=lfo('Sine', hz=.2, to=dict(flt_a_cut='x1.3')),
    vel=dict(flt_a_cut='x1.7', flt_a_res='+.08'), mw=dict(flt_a_cut='x2.4', vhs_wow=.3), at=dict(flt_a_cut='x2', tube_drive='+.14'),
    xy=(('MOAN', dict(flt_a_cut='x2')), ('FOG', dict(verb_mix=.36))),
    macros=[('OPEN', dict(flt_a_cut=4200)), ('VOICE', dict(wt_morph=.95, flt_a_res=.5)), ('GLIDE', dict(glide=700, amp_a=200, flt_a_cut='x.8')), ('FOG', dict(verb_mix=.42, verb_decay=9)),
            ('ALARM', dict(lfo1_rate=8, vhs_wow=.5, vhs_flutter=.4, lfo2_rate=3)), ('SCORCH', dict(tube_drive=.8, tube_mix=1)), ('ASH', dict(crush_mix=.55)), ('TWIN', dict(v2_bbd_mix=.8, wt_drift=.8, v2_bbd_depth=.9, ott_high=6))], **crush(8, 12000, 0))

preset('Hollow Reed', C, 'Darkwave|Square|Hollow|Plaintive', 'Hollow and plaintive, like a clarinet recorded on the wrong speed. Simple tunes sound ancient through it.',
    wt_table='Basics - Square Sine', wt_morph=.2, wt_level=.85, wt_drift=.2, wt_pwm=.1, wt_pwm_rate=.6, **mono(50), **amp(20, 500, .85, 260), vel_amp=.5,
    flt_a_cut=1500, flt_a_res=.1, flt_key=.55, **fenv(15, 500, .6, 260, .12), **chorus('Mode I', .28, .6, .5), **hall(.2, 3.6, .7, 26, 380, .45), **eq(-6, 140, 0, 0.5, 2800), **drive(.5, .35, -11), **tape(.05, .05, .08, .15, 3.6),
    lfo1=lfo('Wander', hz=.6, to=dict(wt_morph='+.06', flt_a_cut='x1.12')), lfo2=vib(5, 9, .6),
    vel=dict(flt_a_cut='x2', amp_a='x.4'), mw=dict(vhs_wow=.3, flt_a_cut='x1.7'), at=dict(flt_a_cut='x1.9', wt_morph='+.2'),
    xy=(('MOUTH', dict(wt_morph='+.18')), ('SPACE', dict(verb_mix=.34))),
    macros=[('REED', dict(flt_a_cut=5000)), ('HOLLOW', dict(wt_morph=.7)), ('SLIDE', dict(glide=240, amp_a=180, flt_a_cut='x.85')), ('CHAPEL', dict(verb_mix=.4, verb_decay=7)),
            ('WARP', dict(vhs_wow=.5, vhs_drift=.5, wt_pwm=.4)), ('SPLIT', dict(tube_drive=.78, tube_mix=1)), ('DUSK', dict(flt_a_cut=600)), ('PAIR', dict(v2_bbd_mix=.8, wt_drift=.8, v2_bbd_depth=.9, ott_high=4))])

preset('Sync Wraith', C, 'Darkwave|Sync|Aggressive|Vocal', 'A sync sweep with a voice inside it. Every note tears open and closes; velocity decides how far.',
    wt_table='Digital - Sync House', wt_morph=.18, wt_level=.75, wt_drift=.2, **mono(45), **amp(4, 800, .75, 240), vel_amp=.5,
    flt_a_cut=2400, flt_a_res=.1, flt_key=.5, flt_drive=.2, **fenv(4, 500, .4, 240, .1), **chorus('Mode I', .28, .6, .5), **hall(.18, 3, .65, 24, 400, .45), **eq(-6, 150, 0, -2.5, 3000), **drive(.5, .3, -11), **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Ramp Down', hz=1.6, to=dict(wt_morph='+.26'), mode='One-shot', uni=True, warp=-.2), lfo2=vib(5.6, 8, .6), lfo3=lfo('Wander', hz=.5, to=dict(wt_morph='+.04')),
    vel=dict(wt_morph='+.12', flt_a_cut='x1.6'), mw=dict(wt_morph='+.25', vhs_wow=.15), at=dict(wt_morph='+.2', tube_mix=.8),
    xy=(('TEAR', dict(wt_morph='+.18')), ('SPACE', dict(verb_mix=.32))),
    macros=[('TONE', dict(flt_a_cut=7500, ott_high=2)), ('TEAR', dict(wt_morph=.5)), ('SWEEP', dict(lfo1_rate=.5, amp_r=700)), ('SPACE', dict(verb_mix=.38, verb_decay=6)),
            ('HAUNT', dict(vhs_wow=.4, lfo2_rate=6.6, v2_bbd_mix=.6)), ('RAGE', dict(tube_drive=.74, tube_mix=1)), ('CLOSE', dict(flt_a_cut=800)), ('CRUSH', dict(crush_mix=.55))], **crush(8, 12000, 0))

preset('Sacrament', C, 'Witch House|Bell|Crushed|Melodic', 'A bell line with the resolution of a dying handheld. Crushed edges, pure pitch, long shadow: the hook.',
    wt_morph=.06, wt_level=.8, wt_drift=.3, **fm('3', .18, .24, .4, 0, .5), **amp(2, 1600, .3, 700), vel_amp=.55,
    flt_a_cut=4500, flt_a_res=.05, flt_key=.4, **chorus('Mode II', .38, .5, .6), **hall(.22, 4, .7, 28, 400, .4), **eq(-6, 150, 0, -1, 3200), **drive(.5, .35, -11), **crush(9, 15000, .35, .45), **tape(.08, .03, .12, 0, .6),
    lfo1=lfo('Wander', hz=.4, to=dict(fm_index='+.06', wt_morph='+.04', flt_a_cut='x1.3')),
    vel=dict(fm_env='+.16', flt_a_cut='x1.5'), mw=dict(crush_mix=.8, vhs_wow=.3), at=dict(fm_index='+.14', flt_a_cut='x1.5'),
    xy=(('BELL', dict(fm_index='+.12')), ('DECAY', dict(crush_mix=.75))),
    macros=[('BELL', dict(fm_index=.32)), ('BLESS', dict(flt_a_cut=10000, ott_high=3)), ('RING', dict(amp_s=.75, amp_r=2400, fm_decay=1.5)), ('CRYPT', dict(verb_mix=.4, verb_decay=8)),
            ('WARP', dict(vhs_wow=.7, vhs_drift=.7, vhs_age=.5, fm_fine=45, v2_bbd_mix=.7)), ('SIN', dict(tube_drive=.78, tube_mix=1)), ('RESOLVE', dict(crush_bits=5, crush_rate=7000, crush_mix=.7)), ('VEIL', dict(flt_a_cut=1200))])

preset('Distorted Idol', C, 'Darkwave|Distorted|Saturated|Bold', 'A saturated lead that stays a note, not a noise. Amp-like push, tight low cut, singing sustain.',
    wt_table='Basics - Saw Morph 03', wt_morph=.4, wt_level=.85, wt_drift=.25, wt_pwm=.15, wt_pwm_rate=.7, **mono(50), **amp(5, 900, .9, 240), vel_amp=.9,
    flt_a_cut=1500, flt_a_res=.12, flt_key=.5, flt_drive=.35, **fenv(4, 600, .55, 260, .14), **chorus('Mode I', .22, .5, .4), **hall(.17, 3, .65, 24, 420, .45), **eq(-7, 170, .5, -3, 3000), **drive(.66, .85, -12, .12, 'Pentode'), post_tilt=-2, post_pivot=2400, **tape(0, 0, 0, 0, 4),
    lfo1=lfo('Wander', hz=.5, to=dict(flt_a_cut='x1.12')), lfo2=vib(5.5, 10, .7),
    vel=dict(tube_drive='+.1', flt_a_cut='x1.6'), mw=dict(tube_drive='+.14', vhs_wow=.18), at=dict(flt_a_cut='x2.2', flt_a_res='+.18'),
    xy=(('TONE', dict(flt_a_cut='x1.8')), ('GAIN', dict(tube_drive='+.12'))),
    macros=[('TONE', dict(flt_a_cut=4500)), ('SHAPE', dict(wt_morph=.95, wt_pwm=.5)), ('SUSTAIN', dict(amp_a=120, amp_r=1400, glide=220)), ('HALL', dict(verb_mix=.36, verb_decay=6)),
            ('VIBRATO', dict(vhs_wow=.4, lfo2_rate=6.4, v2_bbd_mix=.45)), ('GAIN', dict(tube_drive=.88)), ('WAH', dict(flt_a_res=.5, flt_a_cut='x.55')), ('DOUBLE', dict(v2_bbd_mix=.7, wt_drift=.85))])

preset('Phantom Strings', C, 'Darkwave|Strings|Chorused|Gothic', 'Gothic string machine as a solo voice: bright, chorused, a little theatrical. Doubles vocals beautifully.',
    wt_table='Basics - Saw Morph 02', wt_morph=.2, wt_oct='+1', wt_level=.55, wt_drift=.5, wt_pwm=.3, wt_pwm_rate=.9, **amp(35, 600, .9, 420), vel_amp=.5,
    flt_a_cut=2600, flt_a_res=.08, flt_key=.5, **fenv(40, 700, .7, 420, .08), **chorus('Ensemble', .55, .8, .5), **hall(.2, 3.6, .7, 26, 380, .42), **eq(-4, 150, 0, -0.5, 2800), **drive(.5, .25, -12), **wide(),
    lfo1=lfo('Wander', hz=.4, to=dict(flt_a_cut='x1.15')), lfo2=vib(5.6, 9, .5),
    vel=dict(flt_a_cut='x1.7', amp_a='x.4'), mw=dict(v2_bbd_rate=2.6, flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', tube_mix=.75),
    xy=(('LIGHT', dict(flt_a_cut='x1.8')), ('CRYPT', dict(verb_mix=.34))),
    macros=[('LIGHT', dict(flt_a_cut=8000)), ('REEDS', dict(wt_morph=.65, wt_pwm=.6)), ('SWELL', dict(amp_a=420, amp_r=1800)), ('CRYPT', dict(verb_mix=.38, verb_decay=7)),
            ('ENSEMBLE', dict(v2_bbd_rate=2, v2_bbd_mix=.85, wt_drift=1)), ('BLOOD', dict(tube_drive=.7, tube_mix=1)), ('CELLO', dict(sub1_level=.66, flt_a_cut='x.6')), ('WIDTH', dict(haas_width=.65, ott_high=5))], **sub(.5, '0', .7))


# ================================================================================================= PADS
C = 'Dark Pad'

preset('Ash Veil', C, 'Witch House|Lo-Fi|Detuned|Smoky', 'A detuned saw chord seen through smoke. Reduced resolution takes the gloss off; the tape does the rest.',
    wt_table='Basics - Saw Dual 01', wt_morph=.1, wt_level=.75, wt_drift=.75, wt_pwm=.2, wt_pwm_rate=.3, **amp(180, 1200, .85, 1400), vel_amp=.5,
    flt_a_cut=1600, flt_a_res=.14, flt_key=.45, flt_drive=.25, **fenv(200, 1600, .55, 1300, .12), **chorus('Ensemble', .4, .5, .55), **hall(.22, 4.6, .75, 30, 280, .5), **eq(-7, 130, -1, 0, 2600), **drive(.55, .5, -11), **tape(.14, .06, .28, .3, .6), **crush(9, 14000, .3, .5), **wide(),
    lfo1=lfo('Wander', hz=.16, to=dict(flt_a_cut='x1.35', wt_pwm='+.12')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(vhs_wow=.45, flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', tube_drive='+.12'),
    xy=(('BURN', dict(flt_a_cut='x2')), ('SMOKE', dict(verb_mix=.36))),
    macros=[('BURN', dict(flt_a_cut=5500)), ('DETUNE', dict(wt_drift=1, wt_morph=.45)), ('SWELL', dict(amp_a=1600, amp_r=3500)), ('SMOKE', dict(verb_mix=.42, verb_decay=10)),
            ('SEASICK', dict(vhs_wow=.7, vhs_drift=.8, v2_bbd_rate=2, v2_bbd_mix=.7, lfo1_rate=.8)), ('SCORCH', dict(tube_drive=.78, tube_mix=1)), ('PIXEL', dict(crush_bits=6, crush_rate=7000, crush_mix=.65)), ('SHROUD', dict(flt_a_cut=520))])

preset('Cold Machine', C, 'Darkwave|String Machine|Chorused|Icy', 'The string machine of a thousand grey evenings: bright paraphonic reeds, triple chorus, short cold room.',
    wt_table='Basics - Saw Morph 02', wt_morph=.25, wt_level=.75, wt_drift=.35, wt_pwm=.15, wt_pwm_rate=.6, **sub(0, '-1', 0), **amp(90, 500, .95, 700), vel_amp=.5,
    flt_a_cut=3000, flt_a_res=.05, flt_key=.4, **chorus('Ensemble', .62, .75, .5), **hall(.15, 2.6, .55, 18, 320, .5), **eq(-8, 160, -1.5, 1, 2800), **wide(), **drive(.5, .2, -12),
    lfo1=lfo('Wander', hz=.25, to=dict(flt_a_cut='x1.2', wt_morph='+.08')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(v2_bbd_rate=2.4, flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.8', wt_morph='+.25'),
    xy=(('FROST', dict(flt_a_cut='x1.9')), ('ROOM', dict(verb_mix=.3))),
    macros=[('FROST', dict(flt_a_cut=9000)), ('REGISTER', dict(wt_morph=.8)), ('SLOW', dict(amp_a=900, amp_r=2600)), ('HALL', dict(verb_mix=.36, verb_decay=7)),
            ('PHASE', dict(v2_bbd_rate=1.8, v2_bbd_depth=.9, wt_pwm=.6)), ('RUST', dict(tube_drive=.72, tube_mix=1)), ('CELLOS', dict(sub1_level=.26, flt_a_cut='x.6')), ('THAW', dict(flt_a_cut=700))])

preset('Purple Fog', C, 'Witch House|Phased|Psychedelic|Slow', 'Slow phase rotation through a violet chord. The fog machine never stops; the filter opens and closes every twenty seconds.',
    wt_table='Basics - Saw Phaser', wt_morph=.3, wt_level=.75, wt_drift=.5, wt_pwm=.25, wt_pwm_rate=.19, **amp(400, 1200, .9, 1700), vel_amp=.5,
    flt_a_cut=1400, flt_a_res=.2, flt_key=.45, flt_drive=.2, **chorus('Mode II', .4, .3, .6), **hall(.22, 5, .8, 30, 280, .45), **eq(-7, 120, -1, 2, 2600), **drive(.52, .35, -11), **wide(), v2_disp_stages='6 Stg', v2_disp_freq=450, v2_disp_pinch=.6,
    lfo1=lfo('Sine', hz=.09, to=dict(v2_disp_freq='x2.4', wt_morph='+.2')), lfo2=lfo('Sine', hz=.05, to=dict(flt_a_cut='x1.7')),
    vel=dict(flt_a_cut='x1.7', amp_a='x.5'), mw=dict(flt_a_res=.55, flt_a_cut='x1.7'), at=dict(flt_a_cut='x2.1', v2_disp_pinch=.95),
    xy=(('VIOLET', dict(flt_a_cut='x2')), ('FOG', dict(verb_mix=.36))),
    macros=[('VIOLET', dict(flt_a_cut=5000)), ('ROTATE', dict(v2_disp_freq=1800, v2_disp_pinch=.95, wt_morph=.7)), ('SWELL', dict(amp_a=2400, amp_r=4500)), ('FOG', dict(verb_mix=.42, verb_decay=11)),
            ('SWIRL', dict(lfo1_rate=.8, v2_bbd_rate=1.4, wt_pwm=.7)), ('EMBER', dict(tube_drive=.74, tube_mix=1)), ('VELVET', dict(flt_a_cut=500)), ('WIDTH', dict(haas_width=.7, wt_drift=.95, ott_high=6))])

preset('Crypt Choir', C, 'Darkwave|Vocal|Gothic|Cold', 'Monks in a drained cistern. A dark vowel pad that leaves the low end clear for the kick.',
    wt_table='Vocal - Throaty 01', wt_morph=.35, wt_level=.8, wt_drift=.6, wt_pwm=.1, wt_pwm_rate=.3, **sub(0, '-1', 0), **amp(350, 1000, .9, 1500), vel_amp=.5,
    flt_a_cut=2200, flt_a_res=.08, flt_key=.35, form_on='On', form_vowel=2.6, form_mix=.22, form_res=.35, **chorus('Ensemble', .42, .5, .5), **hall(.24, 5, .8, 35, 260, .5), **eq(-6, 130, 0, 3, 2600), **wide(), **drive(.5, .25, -12),
    noise_on='On', noise_hiss=.05, noise_tone=.6, noise_dyn=1,
    lfo1=lfo('Wander', hz=.18, to=dict(wt_morph='+.06', form_vowel='+.3')), lfo2=vib(4.8, 5, 1),
    vel=dict(flt_a_cut='x1.9', amp_a='x.4'), mw=dict(form_vowel='-1', flt_a_cut='x1.6'), at=dict(flt_a_cut='x2', form_mix='+.1'),
    xy=(('VOWEL', dict(form_vowel='-1.6')), ('CISTERN', dict(verb_mix=.38))),
    macros=[('LIGHT', dict(flt_a_cut=7000)), ('VOWEL', dict(form_vowel=1.4, form_mix=.35)), ('PROCESSION', dict(amp_a=2000, amp_r=3500)), ('CISTERN', dict(verb_mix=.44, verb_decay=10)),
            ('CONGREGATE', dict(wt_drift=1, v2_bbd_mix=.75, v2_bbd_rate=2, ott_high=6)), ('CRACK', dict(tube_drive=.74, tube_mix=1)), ('BREATH', dict(noise_hiss=.5, noise_tone=.8)), ('DEEP', dict(sub1_level=.28, flt_a_cut='x.5'))])

preset('Church of Static', C, 'Witch House|Noise|Sacred|Worn', 'A hymn behind a detuned radio. Tape air, slow filter, and a chord that survives whatever you do to it.',
    wt_morph=.36, wt_level=.75, wt_drift=.45, wt_pwm=.3, wt_pwm_rate=.25, **amp(260, 1000, .9, 1500), vel_amp=.5,
    flt_a_cut=1300, flt_a_res=.2, flt_key=.45, flt_drive=.2, **chorus('Mode II', .35, .4, .55), **hall(.22, 4.6, .75, 28, 280, .5), **eq(-6, 130, -.5, 1, 2600), **drive(.54, .45, -11), **tape(.1, .06, .22, .35, .5), **wide(),
    noise_on='On', noise_hiss=.2, noise_crackle=.12, noise_tone=.5, noise_dyn=.95,
    lfo1=lfo('Sine', hz=.1, to=dict(flt_a_cut='x1.6')), lfo2=lfo('Wander', hz=.6, to=dict(noise_tone='+.2', noise_hiss='+.05')),
    vel=dict(flt_a_cut='x1.7', amp_a='x.4'), mw=dict(noise_hiss='+.2', flt_a_cut='x1.7'), at=dict(flt_a_cut='x2', tube_drive='+.1'),
    xy=(('TUNE IN', dict(flt_a_cut='x2')), ('STATIC', dict(noise_hiss='+.18'))),
    macros=[('TUNE IN', dict(flt_a_cut=5000)), ('HYMN', dict(wt_morph=.5, wt_pwm=.9, flt_a_res=.42)), ('SWELL', dict(amp_a=1800, amp_r=3500)), ('NAVE', dict(verb_mix=.42, verb_decay=10)),
            ('WARP', dict(vhs_wow=.7, vhs_drift=.75, vhs_rate=1.5, lfo1_rate=.7, wt_pwm=.6)), ('OVERLOAD', dict(tube_drive=.78, tube_mix=1)), ('STATIC', dict(noise_hiss=.42, noise_crackle=.4)), ('RADIO', dict(ott_low=-11, ott_lox=360, flt_a_res=.45))])

preset('Bruise', C, 'Witch House|Dissonant|Heavy|Slow', 'A chord with a minor second folded into it. Pressure rather than harmony; two fingers are plenty.',
    wt_table='Basics - Saw Squeeze', wt_morph=.15, wt_level=.75, wt_drift=.6, wt_pwm=.3, wt_pwm_rate=.2, **sub(0, '-1', 0), **amp(220, 1400, .85, 1400), vel_amp=.5,
    flt_a_cut=1100, flt_a_res=.22, flt_key=.45, flt_drive=.35, **fenv(300, 2000, .5, 1400, .14), **fm('1.5', .1, 0, 1, 0, .4, 12), **chorus('Ensemble', .32, .35, .5), **hall(.2, 4.6, .8, 28, 260, .5), **eq(-6, 120, -1, 2, 2600), **drive(.56, .5, -11), **wide(),
    lfo1=lfo('Wander', hz=.14, to=dict(flt_a_cut='x1.4', fm_index='+.05')), lfo2=lfo('Sine', hz=.07, to=dict(wt_morph='+.15')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(fm_index='+.16', flt_a_cut='x1.5'), at=dict(flt_a_cut='x2', tube_drive='+.12'),
    xy=(('OPEN', dict(flt_a_cut='x2')), ('HURT', dict(fm_index='+.14'))),
    macros=[('OPEN', dict(flt_a_cut=4200)), ('HURT', dict(fm_index=.36, fm_fine=34)), ('SWELL', dict(amp_a=1800, amp_r=3500)), ('CELL', dict(verb_mix=.38, verb_decay=9)),
            ('THROB', dict(wt_pwm=.85, wt_pwm_rate=2.6)), ('CLOT', dict(tube_drive=.8, tube_mix=1)), ('WEIGHT', dict(sub1_level=.3)), ('NUMB', dict(flt_a_cut=420))])

preset('Drowned Saint', C, 'Witch House|Underwater|Slowed|Sad', 'A slowed-down sample that never existed. Deep wow, rolled highs, resonant undertow: instant three-in-the-morning.',
    wt_table='Vocal - Voxus', wt_morph=.5, wt_level=.8, wt_drift=.5, wt_pwm=.15, wt_pwm_rate=.2, **sub(0, '-1', 0), **amp(90, 1400, .92, 1500), vel_amp=.5,
    flt_a_cut=1000, flt_a_res=.16, flt_key=.45, flt_drive=.2, **fenv(120, 1800, .5, 1400, .12), **chorus('Mode II', .42, .3, .6, 7000), **hall(.24, 5, .8, 30, 260, .55), **eq(-1.5, 110, -1, 2, 2200), **drive(.52, .4, -11), **tape(.34, .04, .4, .4, .42),
    lfo1=lfo('Sine', hz=.12, to=dict(flt_a_cut='x1.6')), lfo2=lfo('Wander', hz=.25, to=dict(wt_morph='+.08')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(vhs_wow=.7, flt_a_cut='x1.7'), at=dict(flt_a_cut='x2.2', wt_morph='+.2'),
    xy=(('SURFACE', dict(flt_a_cut='x2.2')), ('DEPTH', dict(verb_mix=.38))),
    macros=[('SURFACE', dict(flt_a_cut=4500)), ('VOICE', dict(wt_morph=.1)), ('FLOAT', dict(amp_a=1600, amp_r=4000)), ('DEPTH', dict(verb_mix=.44, verb_decay=11)),
            ('SLOWED', dict(vhs_wow=.9, vhs_drift=.9, lfo1_rate=.8, vhs_rate=1.6, v2_bbd_mix=.75, v2_bbd_rate=1.4)), ('SILT', dict(tube_drive=.74, tube_mix=1)), ('UNDERTOW', dict(flt_a_res=.55, sub1_level=.28)), ('DECAY', dict(crush_mix=.55, vhs_age=.75))], **crush(8, 10000, 0))

preset('Black Satin', C, 'Darkwave|PWM|Smooth|Sensual', 'Pulse-width silk with the lights low. Warm, slow, expensive; leaves the whole middle for a voice.',
    wt_morph=.43, wt_pw=.46, wt_level=.75, wt_drift=.45, wt_pwm=.5, wt_pwm_rate=.33, **sub(0, '-1', 0), **amp(280, 900, .9, 1300), vel_amp=.5,
    flt_a_cut=1300, flt_a_res=.12, flt_key=.5, flt_drive=.15, **fenv(350, 1400, .6, 1200, .12), **chorus('Ensemble', .42, .45, .5), **hall(.2, 4, .7, 26, 280, .45), **eq(-7, 130, -2, 3, 2600), **drive(.5, .3, -12), **wide(),
    lfo1=lfo('Wander', hz=.15, to=dict(flt_a_cut='x1.3')), lfo2=lfo('Sine', hz=.06, to=dict(wt_pwm='+.2')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(flt_a_cut='x1.8', wt_pwm_rate=1.8), at=dict(flt_a_cut='x2.1', v2_bbd_mix=.7),
    xy=(('GLOSS', dict(flt_a_cut='x2')), ('ROOM', dict(verb_mix=.32))),
    macros=[('GLOSS', dict(flt_a_cut=5500)), ('PULSE', dict(wt_pw=.2, wt_pwm=.8)), ('SLOW', dict(amp_a=1600, amp_r=3200)), ('ROOM', dict(verb_mix=.38, verb_decay=8)),
            ('RIPPLE', dict(wt_pwm_rate=3, wt_pwm=.9, v2_bbd_rate=2, v2_bbd_mix=.65)), ('HEAT', dict(tube_drive=.72, tube_mix=1)), ('WEIGHT', dict(sub1_level=.3, ott_low=-5)), ('SHADE', dict(flt_a_cut=450))])

preset('Halogen', C, 'Darkwave|Digital|Bright|Clinical', 'Cold digital light on wet tile. Glass partials and a slow flicker, for intros, bridges and crime scenes.',
    wt_table='Basics - Sine Pulse', wt_morph=.22, wt_level=.8, wt_drift=.4, wt_pwm=.2, wt_pwm_rate=.3, **fm('3', .14, .1, 1.6, 0, .5), **amp(60, 1600, .7, 1500), vel_amp=.5,
    flt_a_cut=4500, flt_a_res=.06, flt_key=.35, **chorus('Mode II', .42, .5, .5), **hall(.22, 4.2, .75, 30, 320, .38), **eq(-8, 150, -1, 0, 3200), **wide(),
    lfo1=lfo('Wander', hz=.2, to=dict(fm_index='+.07', wt_morph='+.1')), lfo2=lfo('Glitch', div='1/16', to=dict(wt_level='-.06'), smooth=.2),
    vel=dict(fm_index='+.1', flt_a_cut='x1.5'), mw=dict(fm_index='+.16', v2_bbd_rate=1.8), at=dict(fm_index='+.14', flt_a_cut='x1.5'),
    xy=(('GLARE', dict(fm_index='+.1')), ('TILE', dict(verb_mix=.34))),
    macros=[('GLARE', dict(fm_index=.36)), ('TUBE', dict(wt_morph=.02, flt_a_cut=8000)), ('SOFT ON', dict(amp_a=1200, amp_r=3200)), ('TILE', dict(verb_mix=.4, verb_decay=8)),
            ('FLICKER', dict(lfo1_rate=3, wt_pwm=.8, v2_bbd_rate=2.2, v2_bbd_mix=.6)), ('BALLAST', dict(tube_drive=.76, tube_mix=1)), ('DIM', dict(flt_a_cut=800)), ('CORRODE', dict(crush_mix=.5))], **drive(.5, 0, -12), **crush(8, 13000, 0))

preset('Requiem Pump', C, 'Darkwave|Sidechain|Rhythmic|Grand', 'A funeral chord that breathes with the kick. Quarter-note pump is built in, so it works before you patch anything.',
    wt_table='Basics - Saw Morph 02', wt_morph=.4, wt_level=.85, wt_drift=.55, wt_pwm=.3, wt_pwm_rate=.4, **amp(30, 900, .95, 700), vel_amp=.5,
    flt_a_cut=1500, flt_a_res=.16, flt_key=.45, flt_drive=.2, **chorus('Ensemble', .42, .55, .5), **hall(.2, 3.8, .7, 24, 300, .45), **eq(-2.5, 110, -1, 0, 2600), **drive(.54, .4, -11), **wide(),
    lfo1=lfo('Pump', div='1/4', to=dict(wt_level='+.1', flt_a_cut='x1.3'), smooth=.16), lfo2=lfo('Sine', div='4 bar', to=dict(flt_a_cut='x1.3')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.5'), mw=dict(flt_a_cut='x2.2', flt_a_res='+.1'), at=dict(flt_a_cut='x1.9', tube_drive='+.12'),
    xy=(('OPEN', dict(flt_a_cut='x2')), ('HALL', dict(verb_mix=.34))),
    macros=[('OPEN', dict(flt_a_cut=5500)), ('CHORD', dict(wt_morph=1, wt_pwm=.85)), ('SWELL', dict(amp_a=900, amp_r=2600)), ('HALL', dict(verb_mix=.4, verb_decay=8)),
            ('SWARM', dict(wt_pwm_rate=3, wt_pwm=.8, v2_bbd_rate=1.4)), ('BURN', dict(tube_drive=.76, tube_mix=1)), ('SHIMMER', dict(v2_bbd_mix=.75, wt_drift=.95, ott_high=6)), ('SHROUD', dict(flt_a_cut=520))])


# ================================================================================================= KEYS
C = 'Dark Keys'

preset('Funeral Organ', C, 'Darkwave|Organ|Gothic|Solemn', 'Small pipe organ in a cold chapel: hollow stops, slow tremulant, real weight in the pedals. Built for minor triads.',
    wt_table='Instruments - Organ 02', wt_morph=.4, wt_level=.8, wt_drift=.02, **sub(.22, '0', .1), **amp(14, 500, .95, 320), vel_amp=.65,
    flt_a_cut=2600, flt_a_res=.05, flt_key=.4, **chorus('Mode I', .3, .4, .4), **hall(.22, 4.2, .75, 24, 280, .45), **eq(-5, 120, -1, 2, 2800), **drive(.5, .25, -12), **wide(),
    lfo1=lfo('Sine', hz=5.2, to=dict(wt_level='-.06'), fade=.6), lfo2=lfo('Wander', hz=.3, to=dict(flt_a_cut='x1.2', wt_morph='+.02')),
    vel=dict(flt_a_cut='x1.9', wt_morph='-.06'), mw=dict(flt_a_cut='x2', wt_pwm='+.5'), at=dict(flt_a_cut='x1.9', tube_mix=.8),
    xy=(('STOPS', dict(wt_morph='-.25')), ('CHAPEL', dict(verb_mix=.36))),
    macros=[('SWELL BOX', dict(flt_a_cut=7000)), ('STOPS', dict(wt_morph=.2)), ('LINGER', dict(amp_a=220, amp_r=2400)), ('CHAPEL', dict(verb_mix=.4, verb_decay=9)),
            ('TREMULANT', dict(v2_bbd_rate=3.5, v2_bbd_mix=.7, v2_bbd_depth=.9)), ('BLOWER', dict(tube_drive=.66, tube_mix=1)), ('PEDAL', dict(sub1_level=.3)), ('VEIL', dict(flt_a_cut=700))])

preset('Dead Piano', C, 'Witch House|Piano|Lo-Fi|Haunted', 'An upright left in a flooded house. Dull hammers, drifting pitch, and just enough decay to sound like a memory.',
    wt_table='Instruments - Keys Digital', wt_morph=.6, wt_level=1, wt_drift=.45, **sub(.12, '0', .2), **amp(3, 2600, .08, 700), vel_amp=.6,
    flt_a_cut=1300, flt_a_res=.05, flt_key=.5, flt_drive=.2, **fenv(1, 900, .12, 500, .3), **res('String', .18, 2.6, .4, .22, .25, .4, .08, .15), **hall(.2, 3.4, .65, 22, 300, .5), **eq(-4, 120, 0, 3, 2400), **drive(.6, .7, -10), **tape(.22, .08, .32, .35, .55),
    noise_on='On', noise_crackle=.12, noise_hiss=.05, noise_dyn=.9,
    lfo1=lfo('Wander', hz=.35, to=dict(wt_fine='+5', flt_a_cut='x1.1')),
    vel=dict(flt_a_cut='x2.2', res_bright='+.15'), mw=dict(vhs_wow=.55, flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('HAMMER', dict(flt_a_cut='x1.9')), ('FLOOD', dict(verb_mix=.34))),
    macros=[('HAMMER', dict(flt_a_cut=4200, res_bright=.65)), ('STRINGS', dict(res_mix=.5, res_decay=5)), ('PEDAL', dict(amp_d=6000, amp_r=2600)), ('FLOOD', dict(verb_mix=.4, verb_decay=8)),
            ('WARP', dict(vhs_wow=.9, vhs_drift=.95, vhs_age=.6, vhs_flutter=.6, wt_drift=.9)), ('BLOOD', dict(tube_drive=.78, tube_mix=1)), ('DUST', dict(noise_crackle=.55, noise_hiss=.2, vhs_age=.65)), ('FELT', dict(flt_a_cut=480))])

preset('Grave Bells', C, 'Witch House|Bells|Metallic|Ominous', 'Tubular bells with the pitch intact and the sweetness removed. One note tolls; a fifth ruins the evening.',
    wt_morph=0, wt_level=.8, wt_drift=.3, **fm('3.5', .18, .22, .6, 0, .5), **amp(2, 3800, 0, 2400), vel_amp=.55,
    flt_a_cut=3600, flt_a_res=.04, flt_key=.3, **res('Bell', .24, 4.2, .35, .3, .2, .2, .1, .2), **chorus('Mode I', .25, .3, .45), **hall(.24, 4.8, .8, 26, 300, .45), **eq(-4, 110, 0, -2, 2600), **drive(.56, .6, -9), **tape(.08, .02, .18, .1, .5), **wide(),
    lfo1=lfo('Wander', hz=.3, to=dict(fm_index='+.04', wt_fine='+3')),
    vel=dict(fm_index='+.14', flt_a_cut='x1.5'), mw=dict(vhs_wow=.5, fm_index='+.12'), at=dict(fm_index='+.14', flt_a_cut='x1.4'),
    xy=(('BRONZE', dict(fm_index='+.14')), ('YARD', dict(verb_mix=.36))),
    macros=[('BRONZE', dict(fm_index=.5)), ('TUBE', dict(res_mix=.7, res_bright=.7)), ('TOLL', dict(amp_d=7500, amp_r=5000, res_decay=8)), ('YARD', dict(verb_mix=.44, verb_decay=9)),
            ('WARP', dict(vhs_wow=.65, vhs_drift=.7, v2_bbd_mix=.6)), ('CRACK', dict(tube_drive=.7, tube_mix=1)), ('RUST', dict(crush_mix=.6)), ('EARTH', dict(flt_a_cut=1300))], **crush(8, 11000, 0))

preset('Toy Box', C, 'Witch House|Music Box|Creepy|Delicate', 'A wind-up box that outlived the child. Pure little tines, a wandering spring, and a lid that will not quite close.',
    wt_morph=.02, wt_level=.8, wt_drift=.35, **fm('4', .16, .24, .25, 0, .3), **amp(2, 1800, 0, 900), vel_amp=.6,
    flt_a_cut=5200, flt_a_res=.05, flt_key=.3, **res('Plate', .16, 1.8, .55, .25, .2, .3, .12, .2), **hall(.2, 3, .6, 20, 420, .42), **eq(-6, 180, 0, 0, 3200), **drive(.54, .6, -9), **tape(.24, .12, .3, .3, .65), **wide(),
    lfo1=lfo('Wander', hz=.6, to=dict(wt_fine='+7', fm_index='+.03')),
    vel=dict(fm_index='+.12', flt_a_cut='x1.6'), mw=dict(vhs_wow=.6, fm_index='+.1'), at=dict(fm_index='+.14', flt_a_cut='x1.4'),
    xy=(('TINE', dict(fm_index='+.12')), ('ATTIC', dict(verb_mix=.34))),
    macros=[('TINE', dict(fm_index=.42)), ('CASE', dict(res_mix=.55, res_bright=.75)), ('SPRING', dict(amp_d=4500, amp_r=2600)), ('ATTIC', dict(verb_mix=.4, verb_decay=7)),
            ('UNWIND', dict(vhs_wow=.85, vhs_drift=.9, vhs_rate=1.6, vhs_flutter=.6, vhs_age=.6)), ('RUST', dict(tube_drive=.76, tube_mix=1)), ('BROKEN', dict(crush_bits=6, crush_rate=8000, crush_mix=.7)), ('MUFFLE', dict(flt_a_cut=1100))], **crush(9, 12000, 0))

preset('Cold Electric', C, 'Darkwave|Electric Piano|Chorused|Melancholy', 'A tine piano through a wide eighties chorus, with the warmth turned down one degree. Chords, always chords.',
    wt_morph=.02, wt_level=.85, wt_drift=.25, **fm('1', .18, .22, .5, .04, .35), **sub(.1, '0', .1), **amp(3, 2600, .12, 420), vel_amp=.75,
    flt_a_cut=3600, flt_a_res=.04, flt_key=.35, **chorus('Mode II', .45, .5, .55), **hall(.14, 2.6, .55, 16, 320, .45), **eq(-5, 140, 0, 3, 2800), **drive(.62, .75, -9), **wide(),
    lfo1=lfo('Sine', hz=.25, to=dict(flt_a_cut='x1.15', fm_index='+.03')),
    vel=dict(fm_index='+.15', flt_a_cut='x1.4'), mw=dict(v2_bbd_rate=2.4, fm_index='+.12'), at=dict(fm_index='+.14', tube_drive='+.1'),
    xy=(('TINE', dict(fm_index='+.12')), ('ROOM', dict(verb_mix=.28))),
    macros=[('TINE', dict(fm_index=.44)), ('BELL', dict(wt_morph=.2, fm_feedback=.22)), ('SUSTAIN', dict(amp_s=.4, amp_r=1800)), ('ROOM', dict(verb_mix=.36, verb_decay=6)),
            ('CHORUS', dict(v2_bbd_mix=.8, v2_bbd_rate=1.6, v2_bbd_depth=.9, ott_high=6)), ('BARK', dict(tube_drive=.78, tube_mix=1)), ('TAPE', dict(vhs_wow=.6, vhs_age=.8, vhs_drift=.7, vhs_flutter=.5)), ('VELVET', dict(flt_a_cut=700))], **tape(.03, .02, .08, 0, .6))

preset('Midnight Stab', C, 'Darkwave|Stab|Rave|Chordal', 'A minor stab with the fog already on it. Short, wide, and filtered so it lands between the snare and the vocal.',
    wt_table='Digital - Sync House', wt_morph=.32, wt_level=.85, wt_drift=.4, wt_pwm=.2, wt_pwm_rate=.5, **amp(2.5, 480, .3, 260), vel_amp=.75,
    flt_a_cut=1200, flt_a_res=.18, flt_key=.5, flt_drive=.25, **fenv(1, 280, .18, 220, .34), **chorus('Mode II', .42, .6, .5), **hall(.18, 2.6, .6, 20, 360, .45), **eq(-7, 150, -.5, 2, 2800), **drive(.68, .9, -11), **wide(), **crush(10, 18000, .15, .5),
    lfo1=lfo('Wander', hz=.35, to=dict(flt_a_cut='x1.2')),
    vel=dict(flt_a_cut='x1.9', fenv_d='x1.4'), mw=dict(flt_a_cut='x2.4', flt_a_res='+.1'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('FOG', dict(verb_mix=.34))),
    macros=[('OPEN', dict(flt_a_cut=4500)), ('HOOVER', dict(wt_pwm=.85, wt_pwm_rate=2.4, wt_morph=.6)), ('DECAY', dict(amp_d=1200, amp_s=.5, fenv_d=900, fenv_s=.35)), ('FOG', dict(verb_mix=.42, verb_decay=7)),
            ('WARBLE', dict(v2_bbd_rate=2.6, v2_bbd_mix=.75, v2_bbd_depth=.95)), ('BURN', dict(tube_drive=.84, flt_drive=.6, flt_a_cut='x1.4')), ('PIXEL', dict(crush_bits=6, crush_rate=8000, crush_mix=.65)), ('SHORT', dict(amp_d=260, amp_s=.15, fenv_d=140))])

preset('Harpsichord Noir', C, 'Darkwave|Plucked|Baroque|Gothic', 'Quilled strings in an empty ballroom: bright on top, hollow underneath, with a lute stop on the macro.',
    wt_table='Instruments - BS Elect', wt_morph=.5, wt_level=.95, wt_drift=.2, **amp(2, 2000, .12, 260), vel_amp=.55,
    flt_a_cut=3600, flt_a_res=.06, flt_key=.15, **fenv(1, 500, .2, 250, .2), **res('String', .22, 2.2, .7, .28, .3, .3, .05, .1), **chorus('Mode I', .2, .3, .35), **hall(.18, 2.8, .65, 20, 340, .42), **eq(-2, 90, 0, 1, 3000), **drive(.7, .9, -11), **wide(),
    lfo1=lfo('Wander', hz=.4, to=dict(flt_a_cut='x1.12', wt_morph='+.04')),
    vel=dict(flt_a_cut='x1.9', res_bright='+.15'), mw=dict(res_mix='+.2', flt_a_cut='x1.7'), at=dict(flt_a_cut='x1.8', tube_drive='+.1'),
    xy=(('QUILL', dict(flt_a_cut='x1.8')), ('BALLROOM', dict(verb_mix=.32))),
    macros=[('QUILL', dict(flt_a_cut=9000, res_bright=.9)), ('SECOND', dict(res_mix=.6, res_pos=.3)), ('RING', dict(amp_d=3200, amp_r=1200, res_decay=4.5)), ('BALLROOM', dict(verb_mix=.4, verb_decay=7)),
            ('DETUNE', dict(v2_bbd_mix=.7, v2_bbd_depth=.85, wt_drift=.8, ott_high=5)), ('ROSIN', dict(tube_drive=.88, tube_mix=1)), ('WARP', dict(vhs_wow=.6, vhs_drift=.6, vhs_age=.4)), ('LUTE', dict(flt_a_cut=900, amp_d=520))], **tape(.03, 0, .08, 0, .6))


# ================================================================================================= PLUCKS
C = 'Dark Pluck'

preset('Needle', C, 'Witch House|Square|Sparse|Cutting', 'A thin square point with a long shadow. Programmed in triplets it is the trap-side of witch house.',
    wt_morph=.43, wt_pw=.5, wt_level=.95, wt_drift=.15, **amp(2.5, 460, .14, 260), vel_amp=.75,
    flt_a_cut=1500, flt_a_res=.2, flt_key=.65, flt_drive=.2, **fenv(1, 220, .14, 160, .3), **chorus('Mode I', .2, .4, .4), **hall(.2, 3, .65, 22, 420, .45), **eq(-6, 170, 0, 1, 2800), **drive(.7, .92, -11), **wide(), **crush(9, 16000, .15, .5),
    lfo1=lfo('Wander', hz=.4, to=dict(wt_pw='+.06', flt_a_cut='x1.15')),
    vel=dict(flt_a_cut='x1.9', fenv_d='x1.5'), mw=dict(flt_a_cut='x2.2', amp_d='x1.8'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('POINT', dict(flt_a_cut='x2')), ('SHADOW', dict(verb_mix=.36))),
    macros=[('POINT', dict(flt_a_cut=5500)), ('THIN', dict(wt_pw=.14)), ('LENGTH', dict(amp_d=1100, amp_r=700, fenv_d=700)), ('SHADOW', dict(verb_mix=.42, verb_decay=8)),
            ('WARBLE', dict(vhs_wow=.6, vhs_drift=.6, v2_bbd_mix=.55)), ('VENOM', dict(tube_drive=.84, tube_mix=1)), ('PIXEL', dict(crush_bits=6, crush_rate=8000, crush_mix=.65)), ('BLUNT', dict(flt_a_cut=520))], **tape(.05, 0, .1, 0, .6))

preset('Ice Arp', C, 'Darkwave|Arpeggio|Cold|Sparkling', 'Sixteenths on frozen glass. Bright enough to sequence over a wall of reverb; the filter drifts over four bars.',
    wt_morph=.31, wt_pw=.4, wt_level=.9, wt_drift=.2, **amp(2.5, 420, .2, 180), vel_amp=.6,
    flt_a_cut=2000, flt_a_res=.24, flt_key=.6, **fenv(1, 190, .16, 120, .28), **chorus('Mode II', .4, .6, .5), **hall(.16, 2.6, .55, 16, 420, .42), **eq(-7, 180, -.5, 0, 3000), **drive(.7, .92, -11), **wide(),
    lfo1=lfo('Triangle', div='4 bar', to=dict(flt_a_cut='x1.7')), lfo2=lfo('S&H', div='1/8', to=dict(flt_a_res='+.08'), smooth=.2),
    vel=dict(flt_a_cut='x1.9', fenv_d='x1.4'), mw=dict(flt_a_cut='x2.2', flt_a_res='+.12'), at=dict(flt_a_cut='x1.8', tube_drive='+.1'),
    xy=(('FROST', dict(flt_a_cut='x1.9')), ('CAVE', dict(verb_mix=.32))),
    macros=[('FROST', dict(flt_a_cut=7000)), ('CRYSTAL', dict(wt_morph=.5, wt_pw=.22)), ('LENGTH', dict(amp_d=900, amp_r=420, fenv_d=520)), ('CAVE', dict(verb_mix=.38, verb_decay=7)),
            ('SHIMMER', dict(v2_bbd_mix=.75, v2_bbd_rate=1.8, v2_bbd_depth=.9, ott_high=6)), ('SPARK', dict(flt_a_res=.6)), ('BURN', dict(tube_drive=.92, tube_mix=1, flt_drive=.6)), ('THAW', dict(flt_a_cut=650))])

preset('Muted Chorus', C, 'Darkwave|Guitar|Palm Muted|Post-Punk', 'Palm-muted eighths on a chorused guitar: the rhythm part you never have to record.',
    wt_table='Instruments - Electric Guitar', wt_morph=.3, wt_level=1, wt_drift=.15, **amp(3, 700, .2, 180), vel_amp=.6,
    flt_a_cut=1700, flt_a_res=.06, flt_key=.5, flt_drive=.2, **fenv(1, 220, .2, 140, .26), **res('String', .14, .8, .55, .2, .3, .7, .08, .12), **chorus('Mode II', .5, .7, .55), **hall(.14, 2.2, .5, 14, 380, .45), **eq(-5, 150, 0, 3, 2800), **drive(.72, .95, -10), **wide(),
    lfo1=lfo('Wander', hz=.5, to=dict(flt_a_cut='x1.12', res_pos='+.03')),
    vel=dict(flt_a_cut='x2', res_bright='+.2'), mw=dict(v2_bbd_rate=2.4, flt_a_cut='x3'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('PICK', dict(flt_a_cut='x1.9')), ('ROOM', dict(verb_mix=.28))),
    macros=[('PICK', dict(flt_a_cut=6000, res_bright=.85)), ('PALM', dict(res_damper=.15, res_decay=2.6, res_mix=.3, amp_d=1000, res_bright=.75)), ('SUSTAIN', dict(amp_d=1600, amp_s=.35, amp_r=700)), ('ROOM', dict(verb_mix=.36, verb_decay=6)),
            ('CHORUS', dict(v2_bbd_rate=2.2, v2_bbd_mix=.8, v2_bbd_depth=1)), ('AMP', dict(tube_drive=.86, tube_mix=1)), ('TAPE', dict(vhs_wow=.5, vhs_age=.6, vhs_drift=.5)), ('DARK', dict(flt_a_cut=620))], **tape(.03, .02, .08, 0, .6))

preset('Glass Tooth', C, 'Witch House|FM|Brittle|Glassy', 'A hard glass bite that decays into a pure tone. Cuts through distortion without fighting it.',
    wt_morph=.02, wt_level=.9, wt_drift=.2, **fm('5', .12, .3, .14, 0, .45), **amp(2, 700, .03, 420), vel_amp=.75,
    flt_a_cut=5200, flt_a_res=.06, flt_key=.3, **res('Plate', .12, 1.2, .6, .22, .2, .35, .1, .2), **chorus('Mode I', .25, .4, .45), **hall(.2, 3, .65, 22, 420, .42), **eq(-4, 120, 0, -2, 2800), **drive(.64, .8, -10), **wide(),
    lfo1=lfo('Wander', hz=.5, to=dict(fm_index='+.05')),
    vel=dict(fm_index='+.15', fm_decay='x1.6'), mw=dict(fm_index='+.16', amp_d='x1.6'), at=dict(fm_index='+.16', flt_a_cut='x1.4'),
    xy=(('BITE', dict(fm_index='+.16')), ('VOID', dict(verb_mix=.36))),
    macros=[('BITE', dict(fm_index=.5)), ('SHARD', dict(fm_feedback=.4, fm_decay=.5)), ('RING', dict(amp_d=1600, amp_r=1400, res_decay=2.4)), ('VOID', dict(verb_mix=.42, verb_decay=8)),
            ('WARP', dict(vhs_wow=.7, vhs_drift=.7, v2_bbd_mix=.65, v2_bbd_rate=1.5)), ('ACID', dict(tube_drive=.8, tube_mix=1)), ('CRUMBLE', dict(crush_bits=6, crush_rate=9000, crush_mix=.65)), ('DULL', dict(flt_a_cut=1400))], **crush(9, 14000, 0), **tape(.04, 0, .1, 0, .6))

preset('Hexed Bell', C, 'Witch House|Bell|Detuned|Occult', 'The sour bell that opens every ritual: detuned partials, pitched just right, drowning slowly in its own room.',
    wt_table='Basics - Sine Pulse', wt_morph=.1, wt_level=.9, wt_drift=.5, **fm('3.5', .12, .24, .3, 0, .45), **amp(2, 1100, .02, 800), vel_amp=.6,
    flt_a_cut=3600, flt_a_res=.1, flt_key=.35, **res('Bell', .22, 2.4, .45, .28, .2, .3, .12, .22), **chorus('Mode II', .35, .35, .6), **hall(.24, 4, .75, 26, 380, .45), **eq(-4, 120, 0, 0, 2800), **drive(.6, .75, -9), **tape(.14, .04, .22, .2, .5), **wide(), **crush(9, 14000, .2, .5),
    lfo1=lfo('Wander', hz=.35, to=dict(wt_fine='+6', fm_index='+.04')),
    vel=dict(fm_index='+.14', flt_a_cut='x1.7'), mw=dict(vhs_wow=.6, fm_index='+.14'), at=dict(fm_index='+.16', flt_a_cut='x1.5'),
    xy=(('CURSE', dict(fm_index='+.15')), ('DROWN', dict(verb_mix=.38))),
    macros=[('CURSE', dict(fm_index=.5)), ('METAL', dict(res_mix=.55, res_bright=.75)), ('RING', dict(amp_d=3200, amp_r=2600, res_decay=5)), ('DROWN', dict(verb_mix=.46, verb_decay=10)),
            ('SEASICK', dict(vhs_wow=.85, vhs_drift=.9, v2_bbd_rate=2.4, v2_bbd_mix=.7)), ('BURN', dict(tube_drive=.8, tube_mix=1)), ('ROT', dict(crush_bits=5, crush_rate=7000, crush_mix=.65)), ('BURY', dict(flt_a_cut=1000))])

preset('Gatekeeper', C, 'Darkwave|Gated|Sequence|Hypnotic', 'Hold a chord and it becomes a sixteenth-note machine. The gate is tempo-locked, the filter walks, the groove is yours.',
    wt_morph=.34, wt_pw=.42, wt_level=.36, wt_drift=.3, wt_pwm=.2, wt_pwm_rate=.5, **amp(3, 600, .9, 220), vel_amp=.55,
    flt_a_cut=1300, flt_a_res=.24, flt_key=.5, flt_drive=.2, **chorus('Mode II', .35, .5, .5), **hall(.16, 2.6, .6, 18, 400, .45), **eq(-7, 160, -.5, 0, 2800), **drive(.6, .7, -10), **wide(),
    lfo1=lfo('Ramp Down', div='1/16', to=dict(wt_level='+.6', flt_a_cut='x1.8'), uni='On', smooth=.08), lfo2=lfo('Sine', div='4 bar', to=dict(flt_a_cut='x1.6')),
    vel=dict(flt_a_cut='x1.9', wt_level='+.15'), mw=dict(flt_a_cut='x2.4', flt_a_res='+.12'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('OPEN', dict(flt_a_cut='x2.2')), ('HALL', dict(verb_mix=.32))),
    macros=[('OPEN', dict(flt_a_cut=5000)), ('PULSE', dict(wt_pw=.18, wt_pwm=.7)), ('SMOOTH', dict(wt_level=.85, amp_r=1200)), ('HALL', dict(verb_mix=.4, verb_decay=7)),
            ('SWARM', dict(wt_drift=.95, v2_bbd_rate=2, v2_bbd_mix=.7)), ('BURN', dict(tube_drive=.78, tube_mix=1)), ('RESO', dict(flt_a_res=.62)), ('SHROUD', dict(flt_a_cut=420))])


# ================================================================================================= VOX
C = 'Dark Vox'

preset('Sister Choir', C, 'Darkwave|Choir|Ethereal|Female', 'High, close, almost human. A small choir with consonants dissolved, for ethereal hooks and last choruses.',
    wt_table='Vocal - Voxus', wt_morph=.25, wt_level=.8, wt_drift=.55, **amp(160, 900, .9, 1200), vel_amp=.5,
    flt_a_cut=2600, flt_a_res=.06, flt_key=.5, form_on='On', form_vowel=1.2, form_mix=.22, form_res=.3, **chorus('Ensemble', .45, .55, .5), **hall(.24, 4.4, .78, 30, 340, .42), **eq(-8, 150, -.5, 3, 2800), **drive(.5, .3, -12), **wide(),
    noise_on='On', noise_hiss=.06, noise_tone=.7, noise_dyn=1,
    lfo1=lfo('Wander', hz=.25, to=dict(wt_morph='+.08', flt_a_cut='x1.15')), lfo2=vib(5, 6, .8),
    vel=dict(flt_a_cut='x1.9', amp_a='x.4'), mw=dict(form_vowel='+1.2', flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', wt_morph='+.15'),
    xy=(('OPEN', dict(flt_a_cut='x1.9')), ('NAVE', dict(verb_mix=.38))),
    macros=[('OPEN', dict(flt_a_cut=8000)), ('VOWEL', dict(form_vowel=2.8, wt_morph=.75)), ('SWELL', dict(amp_a=1200, amp_r=3000)), ('NAVE', dict(verb_mix=.44, verb_decay=9)),
            ('ENSEMBLE', dict(v2_bbd_mix=.75, v2_bbd_rate=1.5, wt_drift=1, ott_high=4)), ('TEAR', dict(tube_drive=.76, tube_mix=1)), ('BREATH', dict(noise_hiss=.5, noise_tone=.8)), ('VEIL', dict(flt_a_cut=800))])

preset('Slowed Voice', 'Dark Lead', 'Witch House|Pitched Down|Vocal|Heavy', 'The half-speed vocal lead: low formants, long glide, tape drag. Play one line and leave space for it.',
    wt_table='Vocal - Voxus', wt_oct='-1', wt_morph=.3, wt_level=.9, wt_drift=.12, **sub(.34, '0', .1), **mono(120), **amp(14, 900, .95, 420), vel_amp=.6,
    flt_a_cut=1350, flt_a_res=.12, flt_key=.75, flt_drive=.25, form_on='On', form_vowel=3, form_mix=.25, form_res=.35, **chorus('Mode I', .12, .35, .4), **hall(.22, 3.8, .7, 26, 340, .48), **eq(-1, 120, 0, -2, 2600), **drive(.56, .5, -11), **tape(.22, .05, .3, .3, .5), **wide(),
    lfo1=lfo('Wander', hz=.35, to=dict(form_vowel='+.25', flt_a_cut='x1.15')), lfo2=vib(4.2, 8, .7),
    vel=dict(flt_a_cut='x1.8', wt_morph='+.1'), mw=dict(vhs_wow=.75, flt_a_cut='x2.6'), at=dict(flt_a_cut='x2', form_vowel='-1'),
    xy=(('OPEN', dict(flt_a_cut='x2')), ('DROWN', dict(verb_mix=.38))),
    macros=[('OPEN', dict(flt_a_cut=7000, form_mix=.05)), ('VOWEL', dict(form_vowel=1.8, wt_morph=.5)), ('DRAG', dict(glide=520, vhs_wow=.5, wt_pwm=.5)), ('DROWN', dict(verb_mix=.44, verb_decay=9)),
            ('DOUBLE', dict(v2_bbd_mix=.75, v2_bbd_depth=.95, v2_bbd_rate=1.2, ott_high=5)), ('CHOKE', dict(tube_drive=.8, tube_mix=1)), ('SAMPLER', dict(crush_bits=7, crush_rate=8000, crush_mix=.65)), ('CHEST', dict(sub1_level=.48, flt_a_cut='x.6'))], **crush(9, 12000, 0))

preset('Whisper Sect', C, 'Witch House|Breath|Noise|Unsettling', 'Breath shaped into chords. Pitch is there, barely; everything else is air, consonant and intent.',
    wt_table='Vocal - Throaty 01', wt_morph=.3, wt_level=.75, wt_drift=.5, **amp(120, 900, .85, 1200), vel_amp=.7,
    flt_a_cut=2200, flt_a_res=.14, flt_key=.5, form_on='On', form_vowel=1.8, form_mix=.35, form_res=.4, noise_on='On', noise_hiss=.45, noise_tone=.62, noise_dyn=1, **chorus('Ensemble', .4, .5, .5), **hall(.24, 4, .75, 26, 360, .45), **eq(-8, 170, -.5, 1, 3000), **drive(.6, .7, -12), **wide(),
    lfo1=lfo('Wander', hz=.9, to=dict(noise_hiss='+.14', form_vowel='+.6')), lfo2=lfo('Wander', hz=.2, to=dict(flt_a_cut='x1.3', wt_morph='+.1')),
    vel=dict(flt_a_cut='x1.9', amp_a='x.4'), mw=dict(form_vowel='+1.4', flt_a_cut='x1.6'), at=dict(flt_a_cut='x1.9', noise_hiss='+.2'),
    xy=(('SPEAK', dict(form_vowel='+1.4')), ('CELL', dict(verb_mix=.38))),
    macros=[('OPEN', dict(flt_a_cut=5200)), ('SPEAK', dict(form_vowel=3.2, form_mix=.5)), ('EXHALE', dict(amp_a=1000, amp_r=3200)), ('CELL', dict(verb_mix=.44, verb_decay=9)),
            ('CROWD', dict(v2_bbd_mix=.75, v2_bbd_rate=2, wt_drift=1, ott_high=4)), ('HISS', dict(tube_drive=.74, tube_mix=1)), ('PITCH', dict(wt_level=1, noise_hiss=.05)), ('HUSH', dict(flt_a_cut=520))])

preset('Chopped Hymn', C, 'Witch House|Chopped|Vocal|Rhythmic', 'A choir cut to eighths and reassembled in the wrong order. Vowels change on the grid; hold a chord and it preaches.',
    wt_table='Vocal - Voxus', wt_morph=.4, wt_level=.3, wt_drift=.45, **sub(.08, '0', .3), **amp(6, 800, .9, 420), vel_amp=.5,
    flt_a_cut=2400, flt_a_res=.12, flt_key=.4, form_on='On', form_vowel=2, form_mix=.28, form_res=.35, **chorus('Mode II', .4, .5, .5), **hall(.2, 3.4, .65, 22, 360, .45), **eq(-6, 150, -.5, 2, 2800), **drive(.56, .55, -11), **tape(.1, .03, .18, .2, .5), **wide(), **crush(9, 14000, .2, .5),
    lfo1=lfo('Pump', div='1/8', to=dict(wt_level='+.6', flt_a_cut='x1.5'), smooth=.14), lfo2=lfo('S&H', div='1/8', to=dict(form_vowel='+1.1', wt_morph='+.22'), smooth=.12),
    vel=dict(flt_a_cut='x1.9', wt_level='+.1'), mw=dict(flt_a_cut='x2', form_vowel='+1'), at=dict(flt_a_cut='x1.9', tube_drive='+.1'),
    xy=(('OPEN', dict(flt_a_cut='x1.9')), ('NAVE', dict(verb_mix=.34))),
    macros=[('OPEN', dict(flt_a_cut=6500)), ('VOWEL', dict(form_vowel=3.4, form_mix=.45)), ('UNCUT', dict(wt_level=.8, amp_r=1800)), ('NAVE', dict(verb_mix=.42, verb_decay=8)),
            ('SLOWED', dict(vhs_wow=.85, vhs_drift=.9, vhs_age=.5, v2_bbd_mix=.75, v2_bbd_rate=1.8)), ('SERMON', dict(tube_drive=.78, tube_mix=1)), ('SAMPLER', dict(crush_bits=6, crush_rate=8000, crush_mix=.6)), ('CONFESS', dict(flt_a_cut=650))])


# ================================================================================================= DRONES
C = 'Dark Drone'

preset('Seance', C, 'Witch House|Resonant|Metal|Ritual', 'Bowed metal answering from the next room. A resonator drone with a slow pulse; keep one finger down and wait.',
    wt_morph=.2, wt_level=.6, wt_drift=.6, wt_pwm=.2, wt_pwm_rate=.15, **sub(0, '-1', 0), **amp(350, 2000, .9, 2600), vel_amp=.5,
    flt_a_cut=1900, flt_a_res=.18, flt_key=.45, flt_drive=.25, **fm('3.5', .2, .06, 5, .1, .4), **res('Bell', .25, 5, .6, 0, .5, .25, .1, .22), **chorus('Mode II', .35, .25, .6), **hall(.24, 6, .85, 36, 220, .5), **eq(-5, 90, 0, 4, 2400), **drive(.54, .45, -11), **wide(),
    lfo1=lfo('Wander', hz=.12, to=dict(flt_a_cut='x1.7', res_bright='+.12')), lfo2=lfo('Sine', hz=.07, to=dict(res_mix='+.12', fm_index='+.08')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(flt_a_cut='x2.2', res_bright='+.2'), at=dict(flt_a_cut='x2', tube_drive='+.1'),
    xy=(('SPIRIT', dict(flt_a_cut='x2.2')), ('PARLOUR', dict(verb_mix=.38))),
    macros=[('SPIRIT', dict(flt_a_cut=6000, res_bright=.85)), ('METAL', dict(res_mix=.75)), ('ARRIVAL', dict(amp_a=3500, amp_r=6000)), ('PARLOUR', dict(verb_mix=.56, verb_decay=14)),
            ('PRESENCE', dict(lfo1_rate=1.2, v2_bbd_rate=1.4, wt_pwm=.7)), ('TABLE', dict(tube_drive=.7, tube_mix=1)), ('FLOOR', dict(sub1_level=.25)), ('CANDLE', dict(flt_a_cut=420))])

preset('Rust Engine', C, 'Darkwave|Industrial|Machine|Pulsing', 'A factory idling under the track. Metallic, rhythmic, locked to tempo: industrial movement without a drum loop.',
    wt_table='Basics - Saw Squeeze', wt_morph=.5, wt_level=.8, wt_drift=.02, **fm('3', .2, 0, 1, .12, .3), **sub(.12, '0', 0), **amp(50, 1200, .95, 900), vel_amp=.7,
    flt_a_cut=2400, flt_a_res=.3, flt_key=.4, flt_drive=.4, **chorus('Mode I', .25, .4, .5), **hall(.18, 3.6, .65, 18, 260, .5), **eq(-2, 90, 1, 1, 2000), **drive(.62, .7, -11), **wide(), **crush(8, 12000, .3, .5), noise_on='On', noise_crackle=.14, noise_hiss=.1, noise_tone=.35, noise_dyn=.95,
    lfo1=lfo('Ramp Down', div='1/8', to=dict(flt_a_cut='x1.5', wt_level='+.06'), uni='On', smooth=.12), lfo2=lfo('S&H', div='1/4', to=dict(fm_index='+.08', flt_a_res='+.1'), smooth=.15), lfo3=lfo('Sine', hz=.06, to=dict(wt_morph='+.3')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(flt_a_cut='x2.4', fm_index='+.12'), at=dict(tube_drive='+.12', flt_a_cut='x1.8'),
    xy=(('RPM', dict(fm_index='+.15')), ('HANGAR', dict(verb_mix=.34))),
    macros=[('THROTTLE', dict(flt_a_cut=7000)), ('GEARS', dict(fm_index=.55, fm_feedback=.35)), ('SPOOL', dict(amp_a=2600, amp_r=4000)), ('HANGAR', dict(verb_mix=.4, verb_decay=9)),
            ('STEAM', dict(noise_hiss=.75, noise_tone=.8, noise_crackle=.6)), ('OVERHEAT', dict(tube_drive=.82, tube_mix=1)), ('RUST', dict(crush_bits=5, crush_rate=6000, crush_mix=.65)), ('IDLE', dict(flt_a_cut=420))])

preset('Night Terror', C, 'Darkwave|Tension|Dissonant|Evolving', 'Something at the foot of the bed. Beating partials tighten and loosen and never quite resolve.',
    wt_table='Basics - Saw Phaser', wt_morph=.6, wt_level=.6, wt_drift=.6, wt_pwm=.3, wt_pwm_rate=.2, **fm('1.5', .05, 0, 1, 0, .4, 14), **sub(0, '-1', 0), **amp(900, 2000, .9, 2600), vel_amp=.5,
    flt_a_cut=1100, flt_a_res=.3, flt_key=.4, flt_drive=.3, v2_disp_stages='6 Stg', v2_disp_freq=520, v2_disp_pinch=.7, **chorus('Ensemble', .35, .3, .5), **hall(.22, 6, .85, 34, 220, .5), **eq(-3, 90, -1, 2, 2400), **drive(.58, .5, -11), **wide(),
    lfo1=lfo('Wander', hz=.18, to=dict(flt_a_cut='x1.9', fm_index='+.08')), lfo2=lfo('Sine', hz=.05, to=dict(v2_disp_freq='x2.2', wt_morph='+.25')), lfo3=lfo('Wander', hz=1.4, to=dict(fm_fine='+9')),
    vel=dict(flt_a_cut='x1.8', amp_a='x.4'), mw=dict(flt_a_cut='x2.4', fm_index='+.1'), at=dict(flt_a_cut='x2', tube_drive='+.1'),
    xy=(('DREAD', dict(fm_index='+.16')), ('DARK', dict(verb_mix=.36))),
    macros=[('WAKE', dict(flt_a_cut=3400)), ('DREAD', dict(fm_index=.3, fm_fine=40)), ('CREEP', dict(amp_a=4000, amp_r=6500)), ('VOID', dict(verb_mix=.66, verb_decay=20, ott_high=4, v2_bbd_mix=.6)),
            ('PANIC', dict(lfo1_rate=5, lfo3_rate=6, wt_pwm=.8, wt_pwm_rate=4)), ('SCREAM', dict(tube_drive=.8, tube_mix=1)), ('FLOOR', dict(sub1_level=.26)), ('SLEEP', dict(flt_a_cut=380))])

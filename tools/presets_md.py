#!/usr/bin/env python3
"""Write the player guide from the same XML that JUCE embeds in the plug-in."""
from collections import Counter, defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TITLE = {'Cine': 'Cinematic', 'Witch': 'Witch house', 'IDM': 'IDM'}
ROLE = {'Pad': 'pads', 'Keys': 'keys', 'Strings': 'strings', 'Drone': 'drones', 'Impact': 'impacts',
        'Bass': 'basses', 'Lead': 'leads', 'Vox': 'voices', 'Pluck': 'plucks', 'Pulse': 'pulses'}


def main():
    bank = defaultdict(list)
    counts = Counter()
    for p in ET.parse(ROOT/'Presets/FactoryBank.xml').getroot():
        if p.get('category') == 'Init':
            continue
        style, role = p.get('category').split()
        bank[style, role].append(p)
        counts[style] += 1

    lines = ['# VESSEL · Factory sounds', '',
             f'{sum(counts.values())} instruments plus Init. Search the browser by name, role or character. '
             'Try `reverse`, `vowel` or `triplet`. Use Page Up and Page Down to change category and the arrow keys to load a sound.', '',
             '## Playing the bank', '',
             '- Start with **Paper Moons** and **Sunken Piano** for a quiet opening. Bring in **The Crossing** with pressure and punctuate the last chord with **Iron Choir**.',
             '- Hold **Rain on Tape** over **Club Shroud**. Overlap the bass notes for slides and add **Choir Cut** at half time.',
             '- Play **Rubber Index** against **Pin Matrix**. Leave gaps for **Reset Spring** and let **Divided Air** fill the longer rests.',
             '', 'The first four macros change tone, character, motion and drive. The next four change width or bass weight, colour, envelope and space. '
             'The guide lists the patch-specific labels in panel order. X scans the wavetable and Y opens the filter and room. '
             'Try the mod wheel for pulse width and vowel movement, then pressure for extra harmonics or resonance.', '']
    for style, title in TITLE.items():
        links = [f'[{ROLE[r].capitalize()}](#{style.lower()}-{r.lower()})' for s,r in bank if s == style]
        lines += [f"**{title} · {counts[style]}**  " + ' · '.join(links), '']
    for (style, role), patches in bank.items():
        lines += [f'<a id="{style.lower()}-{role.lower()}"></a>', '',
                  f'## {TITLE[style]} {ROLE[role]} · {len(patches)}', '',
                  '| Sound | Playing notes | Macros 1–4 | Macros 5–8 |', '|---|---|---|---|']
        for p in patches:
            m = p.get('macros').title().split('|')
            lines.append(f"| **{p.get('name')}** | {p.get('description')} | {' · '.join(m[:4])} | {' · '.join(m[4:])} |")
        lines.append('')
    (ROOT/'PRESETS.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    main()

"""Measure the pre-clipper overload counter with dense overlapping notes.

Run with PRESET_BENCH set. "direct" disables only Peak Guard. The clipper
and the final true-peak safety stage remain on for both performances.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

import numpy as np

import bench


def performance(role):
    root = 33 if role == 'bass' else 48 if role == 'lead' else 36
    notes = [(i*.119, .112, root+d, 1.) for i, d in enumerate((0, 0, 7, 0, 0, 2, 0, 12, 0, 7, 7, 0, 3, 2))]
    for i, shift in enumerate((0, 3, 5, -2, 7, 3, 0)):
        for j, interval in enumerate((0, 12, 19, 24, 27, 31)):
            notes.append((1.7+i*.49+j*.003, .86, root+interval+shift, 1.))
    notes.extend((6+i*.043, 2.12, 36+i*2, 1.) for i in range(18))
    return notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bank', type=Path)
    ap.add_argument('report', type=Path)
    ap.add_argument('--jobs', type=int, default=6)
    ap.add_argument('--only', nargs='+')
    args = ap.parse_args()
    engine = bench.Bench(str(args.bank.resolve()), os.environ['PRESET_BENCH'], args.jobs)
    results, jobs = {}, {}
    try:
        for patch in ET.parse(args.bank).getroot():
            name, category = patch.get('name'), patch.get('category')
            if category == 'Init' or (args.only and name not in args.only):
                continue
            notes = performance(bench.role_of(category))
            for label, params in (('direct', {'v2_peak_guard': 0}), ('factory', {})):
                jobs[name, label] = engine.add(name, 9.45, notes, sets=params)
        if not jobs:
            raise ValueError('No patches selected')
        engine.run()
        for (name, label), path in jobs.items():
            audio = np.fromfile(path, 'f4').reshape(-1, 2)
            if len(audio) != round(9.45*bench.SR) or not np.isfinite(audio).all():
                raise ValueError(name)
            results.setdefault(name, {})[label] = dict(
                hits=engine.clips[path], peak=round(bench.peak_db(audio), 3), lufs=round(bench.lufs(audio), 2))
    finally:
        shutil.rmtree(engine.tmp)
    args.report.write_text(json.dumps(results, indent=2))
    for label in ('direct', 'factory'):
        counts = [v[label]['hits'] for v in results.values()]
        print(label, len(counts), 'patches,', np.count_nonzero(counts), 'triggered the clip light,',
              sum(counts), 'overload counts, max dBFS', max(v[label]['peak'] for v in results.values()))
    if any(data['factory']['hits'] > data['direct']['hits'] or data['factory']['peak'] > -1.75
           for data in results.values()):
        raise SystemExit('Check peak or clip counts in the report')


if __name__ == '__main__':
    main()

"""Minimal CLI to run the pipeline on a CSV of demand points.

Usage:
    python -m solar_opt.cli demands.csv

CSV format: each line `x,y` (no header)
"""
import sys
import csv
import json
from .geometry import circle_intersections, R_COVER, place_relays_on_segment
from .cover import greedy_cover, prune_redundant
from .mst import mst_lex


def read_demands(path):
    pts = []
    with open(path, newline='') as f:
        r = csv.reader(f)
        for row in r:
            if not row:
                continue
            x = float(row[0]); y = float(row[1])
            pts.append((x,y))
    return pts


def generate_candidates(demands):
    cand = list(demands)
    n = len(demands)
    for i in range(n):
        for j in range(i+1, n):
            for p in circle_intersections(demands[i], demands[j], R_COVER):
                cand.append(p)
    return cand


def build_covers(demands, candidates):
    covers = []
    for c in candidates:
        cov = [i for i,d in enumerate(demands) if ((d[0]-c[0])**2 + (d[1]-c[1])**2) <= R_COVER**2]
        covers.append(cov)
    return covers


def main():
    if len(sys.argv) < 2:
        print('Usage: python -m solar_opt.cli demands.csv')
        return
    demands = read_demands(sys.argv[1])
    candidates = generate_candidates(demands)
    covers = build_covers(demands, candidates)
    facilities = greedy_cover(demands, candidates, covers)
    facilities = prune_redundant(demands, facilities)
    mst = mst_lex(facilities)

    # compute relays per edge
    relays = []
    for i,j,r,d in mst:
        a = facilities[i]; b = facilities[j]
        rels = place_relays_on_segment(a,b,r)
        relays.extend(rels)

    out = {
        'demands': demands,
        'facilities': facilities,
        'mst': mst,
        'relays': relays,
    }
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()

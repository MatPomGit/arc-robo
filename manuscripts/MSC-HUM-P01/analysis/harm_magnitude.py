"""Post-hoc maximum excess cost by accuracy and acquisition price."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from model import world, decisions, score
from simulate import AXES, FROZEN, INPUT_SHA, digest

def render():
    if digest(FROZEN) != INPUT_SHA:
        raise ValueError("Frozen grid checksum mismatch")
    conf = json.loads(FROZEN.read_text())
    grid = conf["grid"]
    fixed = tuple(F(conf["nominal_prior"][k]) for k in AXES[:3])
    false = F(conf["false_alarm_cost"])
    cells = {}
    for raw in product(*(grid[k] for k in AXES)):
        s,m,d,a,cm,c = map(F,raw)
        result = score(world((s,m,d),a), decisions(fixed,a,cm,c,false),cm,c,false)
        key = raw[3],raw[5]
        maxima = cells.setdefault(key,[F(0),F(0)])
        for i,k in enumerate(("balance","always_read")):
            maxima[i] = max(maxima[i],result["selective"][0]-result[k][0])
    rows = []
    for a in grid["accuracy"]:
        for p in grid["read_cost"]:
            rows.append((a,p,*cells[a,p]))
    assert max(r[2] for r in rows) == F("0.330")
    assert max(r[3] for r in rows) == F("1.563")
    return rows

if __name__ == "__main__":
    for a,p,x,y in render():
        print(a,p,f"{float(x):.3f}",f"{float(y):.3f}",sep=",")

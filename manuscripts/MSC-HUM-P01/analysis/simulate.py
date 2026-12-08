"""Reproduce the frozen MSC-HUM-P01 grid; standard-library Python >= 3.10."""
import argparse
import csv
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

from model import decisions, score, world

ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / "protocol" / "frozen.json"
AXES = ("spare", "omission", "loss", "accuracy", "miss_cost", "read_cost")
INPUT_SHA = "bbeed8ec34727ae161dc7843b0cb8097a280d3452ecc5a008b9e5aeef97bb5a9"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def number(value):
    return "" if value is None else f"{float(value):.9f}"


def run(output):
    if digest(FROZEN) != INPUT_SHA:
        raise ValueError("Frozen protocol grid checksum mismatch")
    conf = json.loads(FROZEN.read_text(encoding="utf-8"))
    nominal = tuple(F(conf["nominal_prior"][k]) for k in AXES[:3])
    false = F(conf["false_alarm_cost"])
    policies, scoring = conf["policies"], conf["scoring"]
    summary = {k: {} for k in ("calibrated", "fixed_prior")}
    worst = {"gain_vs_balance": None, "gain_vs_always_read": None}
    output.mkdir(parents=True, exist_ok=True)
    metrics = output / "metrics.csv"
    with metrics.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow((*AXES, "belief", *(f"{p}_{s}" for p in policies for s in scoring)))
        for raw in product(*(conf["grid"][key] for key in AXES)):
            a, b, d, acc, miss, price = map(F, raw)
            true_prior = (a, b, d)
            states = tuple(world(true_prior, acc))
            for belief, fitted in (("calibrated", true_prior), ("fixed_prior", nominal)):
                result = score(states, decisions(fitted, acc, miss, price, false), miss, price, false)
                writer.writerow((*raw, belief, *(number(x) for p in policies for x in result[p])))
                for comparator in ("balance", "always_read"):
                    delta = result[comparator][0] - result["selective"][0]
                    key = f"gain_vs_{comparator}"
                    group = summary[belief].setdefault(
                        key, {"better": 0, "tie": 0, "worse": 0, "minimum": delta, "maximum": delta}
                    )
                    group["better" if delta > 0 else "worse" if delta < 0 else "tie"] += 1
                    group["minimum"] = min(group["minimum"], delta)
                    group["maximum"] = max(group["maximum"], delta)
                    if belief == "fixed_prior" and (worst[key] is None or delta < worst[key][0]):
                        worst[key] = (delta, dict(zip(AXES, raw, strict=True)))
    for group in summary.values():
        for stats in group.values():
            for field in ("minimum", "maximum"):
                stats[field] = number(stats[field])
    report = {
        "version": conf["version"],
        "arithmetic": "exact rational; CSV values rounded to nine decimal places",
        "metrics_rows": 2 * sum(summary["calibrated"]["gain_vs_balance"][k]
                                for k in ("better", "tie", "worse")),
        "groups": summary,
        "worst_fixed_prior": {k: {"gain": number(v[0]), "scenario": v[1]} for k, v in worst.items()},
        "sha256": {p.name: digest(p) for p in
                   (FROZEN, Path(__file__), ROOT / "analysis" / "model.py", metrics)},
    }
    (output / "manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {report['metrics_rows']} grid rows; Python {sys.version.split()[0]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "results")
    run(parser.parse_args().out)

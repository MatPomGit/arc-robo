"""Exact post-hoc diagnostics without changing the MSC-HUM-P01 v1.0 grid."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

from model import decisions, score, world
from simulate import AXES, FROZEN, INPUT_SHA, digest


def conditional_risks(rows, plans, cost, price, false_cost):
    """Unnormalized true-world risks per observed balance for both actions."""
    risks = defaultdict(lambda: [F(0), F(0), F(0)])
    for balance, m, y, mass in rows:
        alarm, after, _ = plans[balance]
        risks[balance][0] += mass * (cost * m * (not alarm) + false_cost * (1-m) * alarm)
        risks[balance][1] += mass * (price + cost * m * (not after[y]) + false_cost * (1-m) * after[y])
        risks[balance][2] += mass
    return risks


def diagnose():
    if digest(FROZEN) != INPUT_SHA:
        raise ValueError("Frozen protocol grid checksum mismatch")
    conf = json.loads(FROZEN.read_text(encoding="utf-8"))
    grid = conf["grid"]
    fixed = tuple(F(conf["nominal_prior"][k]) for k in AXES[:3])
    false = F(conf["false_alarm_cost"])
    cells = defaultdict(lambda: dict(scenarios=0, worse_balance=0, worse_always=0))
    harms = defaultdict(int)
    examples = {}
    counts = defaultdict(int)
    for raw in product(*(grid[key] for key in AXES)):
        spare, omitted, lost, accuracy, cost, price = map(F, raw)
        true = (spare, omitted, lost)
        rows = list(world(true, accuracy))
        opt = decisions(true, accuracy, cost, price, false)
        chosen = decisions(fixed, accuracy, cost, price, false)
        best = conditional_risks(rows, opt, cost, price, false)
        fixed_risk = conditional_risks(rows, chosen, cost, price, false)
        acquisition = terminal = F(0)
        details = []
        for l, (r0, r1, mass) in best.items():
            b0, b1, _ = fixed_risk[l]
            buy = int(chosen[l][2])
            acquisition += best[l][buy] - min(r0, r1)
            terminal += fixed_risk[l][buy] - best[l][buy]
            if mass:
                details.append({"balance": l, "mass": str(mass),
                                "loss_balance": str(b0/mass), "loss_read": str(b1/mass),
                                "fixed_buys": bool(buy), "calibrated_buys": opt[l][2]})
        nominal = score(rows, chosen, cost, price, false)
        oracle = score(rows, opt, cost, price, false)
        total = nominal["selective"][0]
        if min(acquisition, terminal) < 0 or acquisition + terminal != total - oracle["selective"][0]:
            raise ArithmeticError("Exact regret decomposition failed")
        worse_b = total > nominal["balance"][0]
        worse_a = total > nominal["always_read"][0]
        cell = cells[(raw[3], raw[5])]
        cell["scenarios"] += 1
        cell["worse_balance"] += worse_b
        cell["worse_always"] += worse_a
        counts["cells"] += 1
        counts["positive_acquisition"] += acquisition > 0
        counts["positive_terminal"] += terminal > 0
        counts["positive_both"] += acquisition > 0 and terminal > 0
        for label, harmed, comparator in (("balance", worse_b, "balance"),
                                          ("always", worse_a, "always_read")):
            if not harmed:
                continue
            harms[label] += 1
            harms[label + "_acquisition"] += acquisition > 0
            harms[label + "_terminal"] += terminal > 0
            harms[label + "_both"] += acquisition > 0 and terminal > 0
            penalty = total - nominal[comparator][0]
            if label not in examples or penalty > F(examples[label]["penalty"]):
                examples[label] = {
                    "grid": dict(zip(AXES, raw, strict=True)), "penalty": str(penalty),
                    "comparator_cost": str(nominal[comparator][0]),
                    "selective_cost": str(total), "oracle_selective_cost": str(oracle["selective"][0]),
                    "acquisition_regret": str(acquisition), "terminal_regret": str(terminal),
                    "conditional": sorted(details, key=lambda x: x["balance"]),
                }
    return {
        "analysis": "post-hoc decomposition and stratification of the frozen grid",
        "frozen_sha256": INPUT_SHA,
        "analysis_sha256": {p.name: digest(p) for p in (Path(__file__), Path(__file__).with_name("model.py"))},
        "counts": dict(counts), "harm_counts": dict(harms), "worst_examples": examples,
        "map": [{"accuracy": a, "price": p, **cells[a,p]} for a in grid["accuracy"] for p in grid["read_cost"]],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=FROZEN.parents[1] / "results" / "diagnostics-v1.1.0.json")
    args = parser.parse_args()
    args.out.write_text(json.dumps(diagnose(), indent=2) + "\n", encoding="utf-8")

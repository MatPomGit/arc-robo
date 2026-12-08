"""Summarize existing metrics; no changes to the frozen analysis."""
import argparse
import csv
from decimal import Decimal
from pathlib import Path
from statistics import mean
import re
import sys

POLICIES = ("balance", "always_read", "selective", "count", "accept")
METRICS = ("total_cost", "read_rate", "miss_rate_given_omission",
           "false_alarm_given_complete")
BELIEFS = ("calibrated", "fixed_prior")


def summarize(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 1944 or any(row["belief"] not in BELIEFS for row in rows):
        raise ValueError("Expected 1944 rows in the two frozen belief regimes")
    for belief in BELIEFS:
        group = [row for row in rows if row["belief"] == belief]
        if len(group) != 972:
            raise ValueError("Expected 972 rows per belief regime")
        for policy in POLICIES:
            values = [mean(Decimal(row[f"{policy}_{metric}"]) for row in group)
                      for metric in METRICS]
            yield (belief, policy, *values)


def check_table(rows, tex):
    """Fail if any of the 40 rounded manuscript values or row labels differ."""
    table = re.search(
        r"\\label\{tab:secondary\}.*?\\begin\{tabular\}\{[^}]+\}(.*?)\\end\{tabular\}",
        tex.read_text(encoding="utf-8"), re.S,
    )
    if table is None:
        raise ValueError("Missing secondary-metrics table")
    actual = []
    for line in table.group(1).splitlines():
        if line.strip().endswith(r"\\") and "&" in line:
            actual.append(tuple(value.strip() for value in line.strip()[:-2].split("&")))
    labels = {"balance": "Balance only", "always_read": "Always read",
              "selective": "Selective", "count": "Count alarm", "accept": "No alarm"}
    expected = [("Beliefs", "Policy", "Cost", "Read", "Miss", "False alarm")]
    for belief, policy, cost, *rates in rows:
        group = {"calibrated": "Calibrated", "fixed_prior": "Fixed prior"}[belief]
        expected.append((group if policy == "balance" else "", labels[policy],
                         f"{cost:.3f}", *(f"{rate * 100:.1f}" for rate in rates)))
    if actual != expected:
        raise ValueError(f"Secondary table mismatch: expected {expected!r}; got {actual!r}")
    print("PASS: 40 secondary table values and labels match regenerated CSV", file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metrics", type=Path)
    parser.add_argument("--check-tex", type=Path, help="Verify manuscript table against CSV")
    args = parser.parse_args()
    rows = list(summarize(args.metrics))
    if args.check_tex:
        check_table(rows, args.check_tex)
    print(",".join(("belief", "policy", *METRICS)))
    for belief, policy, *values in rows:
        print(",".join((belief, policy, *(f"{value:.6f}" for value in values))))

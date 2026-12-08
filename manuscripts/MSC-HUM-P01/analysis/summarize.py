"""Summarize existing metrics; no changes to the frozen analysis."""
import argparse
import csv
from decimal import Decimal
from pathlib import Path
from statistics import mean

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
            yield (belief, policy, *(f"{value:.6f}" for value in values))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metrics", type=Path)
    args = parser.parse_args()
    print(",".join(("belief", "policy", *METRICS)))
    for row in summarize(args.metrics):
        print(",".join(row))

"""Exact observation and decision model for MSC-HUM-P01."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def world(prior, accuracy):
    """Yield (balance, omission, signal, probability) for all 16 states."""
    for s, m, d, y in product((0, 1), repeat=4):
        mass = F(1)
        for value, chance in zip((s, m, d), prior, strict=True):
            mass *= chance if value else 1 - chance
        mass *= accuracy if y == m else 1 - accuracy
        yield s + m - d, m, y, mass


def decisions(prior, accuracy, miss_cost, read_cost, false_cost=F(1)):
    """Choose from shared observation probabilities, never from true states."""
    joint = defaultdict(F)
    for balance, m, signal, mass in world(prior, accuracy):
        joint[balance, signal, m] += mass

    def choose(omitted, complete):
        miss, alarm = miss_cost * omitted, false_cost * complete
        return alarm < miss, min(alarm, miss)

    plans = {}
    for balance in range(-1, 3):
        mass = [sum(joint[balance, y, m] for y in (0, 1)) for m in (0, 1)]
        base_alarm, base_risk = choose(mass[1], mass[0])
        branches = [choose(joint[balance, y, 1], joint[balance, y, 0]) for y in (0, 1)]
        read = sum(risk for _, risk in branches) + read_cost * sum(mass) < base_risk
        plans[balance] = base_alarm, tuple(alarm for alarm, _ in branches), read
    return plans


def score(states, plans, miss_cost, read_cost, false_cost=F(1)):
    names = ("balance", "always_read", "selective", "count", "accept")
    totals = {name: [F(0)] * 4 for name in names}
    prevalence = F(0)
    for balance, omission, signal, mass in states:
        prevalence += mass * omission
        base, after, read = plans[balance]
        choices = (
            (False, base), (True, after[signal]),
            (read, after[signal] if read else base),
            (False, balance != 0), (False, False),
        )
        for name, (buy, alarm) in zip(names, choices, strict=True):
            miss = omission and not alarm
            fa = not omission and alarm
            row = totals[name]
            row[0] += mass * (buy * read_cost + miss * miss_cost + fa * false_cost)
            row[1] += mass * buy
            row[2] += mass * miss
            row[3] += mass * fa
    return {
        name: (cost, read, miss / prevalence if prevalence else None,
               fa / (1 - prevalence) if prevalence < 1 else None)
        for name, (cost, read, miss, fa) in totals.items()
    }

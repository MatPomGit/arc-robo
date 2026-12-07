# Plan badania MSC-HUM-P02

Wersja 0.2.0, 2026-12-07. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

Kiedy dopasowanie globalne z możliwością pozostawienia elementu bez pary przewyższa zachłanne kompletowanie?

## Hipoteza i metoda

Global matching with an explicit unmatched-item option is expected to reduce ground-truth error cost relative to greedy and maximum-cardinality matching in regimes with ambiguous descriptors and missing partners.

The benchmark compares greedy matching, maximum-cardinality matching with a common observable scoring rule, and minimum-observable-cost matching with optional rejection on the same admissible undirected graph. All strategies account for structurally unmatched items, including odd batches and graphs without a perfect matching. True pair identities are withheld from the algorithms.

## Wynik główny i analiza

Jednostka analizy: One independently generated batch.

Wynik główny: Expected total matching and unmatched-item cost per batch (normalized cost units per batch).

Wyniki dodatkowe:
- Incorrect pair count (pairs per batch).
- Correctly recovered pair count (pairs per batch).
- Unmatched item count (items per batch).
- Solver runtime (seconds per batch).

Paired batch-level total error costs are evaluated using hidden ground truth. Enumeration of small graphs verifies optimization of the observable objective; a separate privileged ground-truth optimum provides a lower bound rather than an online comparator. Sensitivity analysis varies missingness, descriptor noise and batch size.

## Granice wnioskowania

Socks illustrate a generic parts-kitting problem. The bipartite formulation applies only where a genuine partition is justified. Observable scores and ground-truth error costs have distinct roles; tuning and evaluation use separate batches.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Brak wyników.

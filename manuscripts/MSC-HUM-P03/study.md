# Plan badania MSC-HUM-P03

Wersja 0.2.0, 2026-12-07. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

Kiedy koszt konsultacji instrukcji jest uzasadniony oczekiwanym ograniczeniem poprawek?

## Hipoteza i metoda

Risk-adaptive consultation is expected to reduce expected episode time relative to always-read and never-read strategies in some heterogeneous task graphs, accounting for incomplete episodes.

The study compares always-read, never-read and risk-adaptive consultation on matched simulated assembly task graphs, varying instruction time, error probability and rework cost. Before evaluation the protocol specifies a finite termination rule and the time or time-equivalent penalty for unfinished episodes; all assigned episodes enter the primary comparison.

## Wynik główny i analiza

Jednostka analizy: One independent assembly task-graph episode.

Wynik główny: Expected total assembly episode time including consultation, rework and prespecified failure handling (seconds per episode).

Wyniki dodatkowe:
- Instruction consultation time (seconds per episode).
- Rework time (seconds per episode).
- Assembly completion rate (proportion).

Paired episode-level time differences and analytical break-even conditions quantify the trade-off. Small task graphs are verified by enumeration or dynamic programming; sensitivity analysis varies instruction effectiveness, dependencies and risk estimation error.

## Granice wnioskowania

The model supports conclusions about simulated policies, while claims about actual human reading behavior require independent empirical evidence.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Brak wyników.

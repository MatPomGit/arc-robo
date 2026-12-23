# Plan badania MSC-HUM-P03

Wersja 0.3.0, 2026-12-23. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

Kiedy koszt konsultacji instrukcji jest uzasadniony oczekiwanym ograniczeniem poprawek?

## Hipoteza i metoda

Risk-adaptive consultation is expected to reduce expected episode time relative to always-read and never-read strategies in some heterogeneous task graphs, accounting for incomplete episodes.

The proposed comparison includes always-read, never-read, local risk, additive graph risk and overlap-aware graph risk on matched simulated assembly graphs. At final verification the affected operations are the union of inclusive successor sets for all intrinsic errors; each repair is charged once. Candidate analytical model and experimental factors are specified in [main.tex](main.tex). Before evaluation the protocol specifies a finite termination rule and the time or time-equivalent penalty for unfinished episodes; all assigned episodes enter the primary comparison.

## Wynik główny i analiza

Jednostka analizy: One independent assembly task-graph episode.

Wynik główny: Expected total assembly episode time including consultation, rework and prespecified failure handling (seconds per episode).

Wyniki dodatkowe:
- Instruction consultation time (seconds per episode).
- Rework time (seconds per episode).
- Assembly completion rate (proportion).

The primary contrast is the paired episode-level difference in total score for overlap-aware versus local risk selection. Analytical break-even conditions, graph controls and the additive-risk comparison isolate the proposed mechanism. Small task graphs are verified by enumeration or dynamic programming; sensitivity analysis varies instruction effectiveness, dependencies and risk estimation error.

## Granice wnioskowania

The model supports conclusions about simulated policies, while claims about actual human reading behavior require independent empirical evidence.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Szkic modelu i kandydacka tabela scenariuszy nie są zamrożonym protokołem. Brak wyników.

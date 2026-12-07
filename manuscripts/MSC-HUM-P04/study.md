# Plan badania MSC-HUM-P04

Wersja 0.2.0, 2026-12-07. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

W jakich warunkach selektywne porządkowanie stanowiska minimalizuje łączny koszt wyszukiwania i organizacji?

## Hipoteza i metoda

Demand-adaptive selective organization is expected to reduce total workload time relative to prespecified fixed organization policies in some heterogeneous demand and relocation-cost regimes.

The proposed discrete-event simulation compares no tidying, periodic full tidying, static frequency-based placement and demand-adaptive selective placement on matched retrieval sequences. All policies account for initial organization, retrieval, relocation and the prespecified terminal condition; static placement uses training or prior frequency information rather than future test requests.

## Wynik główny i analiza

Jednostka analizy: One independently generated retrieval workload.

Wynik główny: Expected total retrieval and organization time per workload (seconds per workload).

Wyniki dodatkowe:
- Retrieval time (seconds per workload).
- Relocation time (seconds per workload).
- Reorganization count (events per workload).

Paired workload-level time differences quantify the trade-off. Analytical limiting cases and small-layout enumeration verify the model, while sensitivity analysis varies demand skew, layout and relocation cost.

## Granice wnioskowania

The simulation concerns retrieval and organization costs under specified layouts. Empirical conclusions about human ergonomics require separate evidence.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Brak wyników.

# Plan badania MSC-HUM-P04

Wersja 0.3.0, 2026-12-23. Właściciel naukowy: Mateusz Pomianek.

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


## Kandydat rozszerzenia T01 (REVISE/HOLD)

Przed akceptacją zakresu rozpatrzyć koszt oczekiwanej korekty błędu pobrania, oddzielnie od pobrania i relokacji. W modelu prospektywnym dodatkowy czas korekty jest warunkowy na pomyłkę; nie stanowi pomiaru ergonomii. Dla pary układów wartość relokacji G = B + Q - M: B to zmiana czasu pobrań, Q zmiana oczekiwanego czasu korekt, M koszt zmiany i różnica kosztów końcowych. Rozważyć politykę zachowawczą, wymagającą dodatniej dolnej granicy G, względem mocnej polityki selektywnej używającej oszacowania punktowego ryzyka, z identycznym zbiorem ruchów i informacją. Przy zerowym wpływie sąsiedztwa wykonać kontrolę ujemną; gdy zbiór niepewności jest singletonem obie polityki muszą się zgadzać. Propozycja robocza: 4/8 miejsc, 40/160 pobrań, stabilny i zmienny rozkład żądań, wspólne ślady i zmienne losowe, koszty końcowe pełnego odtworzenia układu, sparowany estymand czasu na obciążenie i precyzja po pilotażu. Parametry i N pozostają niezamrożone. Uzupełnienie precedensów znajduje się w protocol/novelty.md. Nie uruchomiono eksperymentu, T02 nadal BLOCKED.

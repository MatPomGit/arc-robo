# Plan badania MSC-HUM-P01

Wersja 0.2.0, 2026-12-07. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

Czy probabilistyczna kontrola bilansu części obniża koszt błędów montażowych względem prostych reguł?

## Hipoteza i metoda

A posterior-risk inspection policy is expected to lower mean total cost relative to prespecified count-based policies in some model regimes, including sensitivity to prior misspecification.

The proposed simulation compares always-inspect, never-inspect, count-threshold and posterior-risk policies on matched assembly scenarios containing spare, omitted and lost components. Optional sensor fusion is contingent on the novelty audit and is assessed separately with matched information access.

## Wynik główny i analiza

Jednostka analizy: One independent assembly scenario.

Wynik główny: Expected total inspection and assembly-error cost per assembly (normalized cost units per assembly).

Wyniki dodatkowe:
- Undetected assembly error rate (proportion).
- False alarm rate among error-free assemblies (proportion).
- Inspection rate (proportion).

Paired scenario-level cost differences quantify performance; exact enumeration of small state spaces verifies posterior calculations. Sensitivity analysis varies prior probabilities, observation error and cost ratios.

## Granice wnioskowania

Simulated ground truth is reserved for scoring and independent checks. The model represents component accounting rather than physical assembly certification.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Brak wyników.

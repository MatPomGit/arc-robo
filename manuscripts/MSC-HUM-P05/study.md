# Plan badania MSC-HUM-P05

Wersja 0.2.0, 2026-12-07. Właściciel naukowy: Mateusz Pomianek.

## Pytanie badawcze

Kiedy celowe oczekiwanie robota ogranicza koszt realizacji zleceń montażowych bez nadmiernego wzrostu opóźnień?

## Hipoteza i metoda

State-dependent waiting is expected to reduce mean job cost relative to immediate dispatch and fixed batching in some setup-cost and arrival regimes while meeting prespecified delay constraints.

The proposed discrete-event simulation compares immediate dispatch, fixed batching with a time limit and state-dependent waiting under matched job arrivals and changeover costs. A finite workload with queue drainage is the default evaluation design; any steady-state alternative must account for stability, unfinished jobs and terminal costs in the protocol.

## Wynik główny i analiza

Jednostka analizy: One independently generated job-arrival replication.

Wynik główny: Expected total cost per completed job with complete terminal workload accounting (normalized cost units per completed job).

Wyniki dodatkowe:
- Throughput (jobs per unit time).
- 95th percentile job latency (seconds).
- Changeover count (events per replication).
- Latency limit violation rate (proportion).

Paired replication-level cost differences, throughput, tail latency and delay violations characterize performance. Exact small-instance schedules supply an offline lower bound rather than an online comparator; sensitivity analysis varies arrival intensity, setup costs and waiting penalties.

## Granice wnioskowania

Online policies share the same information about arrivals and cannot access future jobs. The study assesses simulated scheduling, with physical robotic performance outside its current scope.

Badanie obliczeniowe w Pythonie, bez rekrutacji i aparatury. Parametry liczbowe, liczba replikacji, koszty, progi i reguły decyzji wymagają zamrożenia w protokole po audycie nowości. Status IDEA_HOLD; wykonanie badań wymaga GO. Brak wyników.

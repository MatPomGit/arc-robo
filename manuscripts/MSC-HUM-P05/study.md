# Plan badania MSC-HUM-P05

Wersja 0.3.0, 2026-12-23. Właściciel naukowy: Mateusz Pomianek.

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


## Uzupełnienie koncepcyjne T01 (do odbioru)

Model dwóch gałęzi rozdziela przejście A→B i B→A, sumę czasów przepływu oraz celową bezczynność. Próg opłacalności w ograniczonym przykładzie wynosi q*=H/(G_A/2+H), przy G_A>0 i H=(h+c)w>0; mianownik uwzględnia dwa zlecenia w pierwszej gałęzi i jedno w drugiej. Zysk kosztowy nie oznacza spełnienia ograniczenia opóźnienia B. Przykłady rachunkowe w main.tex nie są symulacją ani wynikiem pomiarów.

Porównanie po GO: FIFO, stały limit grupowania, Balance (oryginał dla symetrycznego przypadku), strategia zależna od przezbrojeń bez dobrowolnego oczekiwania oraz odpowiadająca jej strategia z możliwością oczekiwania. Wspólne strumienie, jawny budżet strojenia, rozłączne ślady testowe, opróżnienie skończonej kolejki. Proponowany koszt: (suma bezpośrednich kosztów przezbrojeń + h·suma czasów przepływu + c·celowa bezczynność)/n; próg opóźnień i wagi wymagają zamrożenia. Podstawowa jednostka to niezależny ślad, nie pojedyncze zlecenie. Analiza sparowanych różnic i oddzielnych miar kosztowych, p95 oraz odsetka przekroczeń; bootstrap na poziomie śladów. Szczegóły projektowe i proponowane kontrole są w main.tex. Stan T01 BLOCKED, T02–T09 NOT_RUN; nie aktywowano badania.

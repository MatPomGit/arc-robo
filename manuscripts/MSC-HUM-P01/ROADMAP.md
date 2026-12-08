# Roadmap: MSC-HUM-P01 · Paradoks nadmiarowej śrubki

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 0.4.0, 2026-12-08. Status: IDEA_HOLD. Cel: Ocena kosztu decyzji o kontroli kompletności montażu przy niepewnym bilansie części.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt nowości: assembly verification, kitting errors, poka-yoke, Bayesian inspection i cost-sensitive inspection. | Macierz źródeł i porównań z istniejącymi regułami; wskazana luka poza elementarnym twierdzeniem Bayesa; decyzja GO/NO-GO. Rejestr baz, dokładnych zapytań i dat, identyfikatorów źródeł, najbliższego komparatora oraz falsyfikowalnego wkładu; samo dopasowanie tematyczne nie uzasadnia GO. | protocol/novelty.md | brak | BLOCKED | [Audyt i rekomendacja](protocol/novelty.md); decyzja GO/NO-GO właściciela nieodnotowana |
| T02 | Zdefiniować bilans L=S+M-D: zapasy, pominięte operacje i utracone części; warunki wykonalności i model obserwacji. | Formalny model stanów, priory, koszty inspekcji i błędów; estymand: różnica oczekiwanego kosztu na montaż; osobne scenariusze błędów modelu. | protocol/protocol.md | T01 + GO właściciela | BLOCKED | NOT_RUN |
| T03 | Wyprowadzić decyzję Bayesa i próg kosztowy dla inspekcji; wskazać przypadki nierozróżnialności. | Niezależna enumeracja małych stanów; analityczne przypadki graniczne i sprawdzenie normalizacji posterioru. | analysis/model.py, tests/test_model.py | T02 | BLOCKED | NOT_RUN |
| T04 | Zaimplementować generator stanów oraz reguły: zawsze kontroluj, nigdy nie kontroluj, progi licznikowe i decyzja bayesowska. | Wspólne obserwacje, porównywalny dostęp do informacji, testy utraconych części i fałszywych alarmów. Fuzja czujników tylko po uzasadnieniu. | analysis/simulate.py, tests/test_simulate.py | T03 | BLOCKED | NOT_RUN |
| T05 | Pilotaż Monte Carlo i zamrożenie siatki parametrów. | Uzasadniona liczba replikacji przez precyzję MC; zamrożone rozkłady, zakresy, ziarna, reguły wyboru polityki i oddzielny zbiór testowy. | protocol/frozen.json, results/pilot.json | T04 | BLOCKED | NOT_RUN |
| T06 | Wykonać sparowane symulacje kosztów, błędów niewykrytych i fałszywych alarmów. | Kompletne wyniki także dla niekorzystnych scenariuszy; zapis konfiguracji, SHA, ziaren i wersji zależności. | results/manifest.json, results/metrics.csv | T05 | BLOCKED | NOT_RUN |
| T07 | Wyznaczyć obszary opłacalności i odporności na błędne priory. | Różnice kosztów z przedziałami niepewności MC; krzywe progowe, mapa kosztów i analiza identyfikowalności. | analysis/analyze.py, figures/ | T06 | BLOCKED | NOT_RUN |
| T08 | Opracować kompletny manuskrypt z wynikami, ograniczeniami i bibliografią; dobrać aktualny szablon TiAM po weryfikacji wymagań. | Kompilowalny PDF, podpisane rysunki z osiami i jednostkami, komplet cytowań, audyt zgodności twierdzeń z wynikami, brak fikcyjnych danych. | main.tex, references.bib, PDF | T07 | BLOCKED | NOT_RUN |
| T09 | Przeprowadzić niezależną recenzję naukową i odtworzenie obliczeń z przypiętej rewizji. | Udokumentowana zgodność metryk i rysunków, usunięcie błędów blokujących, decyzja o gotowości do zgłoszenia i odrębna zgoda właściciela. | protocol/review.md, results/manifest.json | T08 | BLOCKED | NOT_RUN |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne dopuszczalne zadanie: domknąć T01. Sprawdzić najbliższą pracę o kosztach inspekcji i przedstawić właścicielowi decyzję dla zawężonego wkładu. T02 pozostaje zablokowane.

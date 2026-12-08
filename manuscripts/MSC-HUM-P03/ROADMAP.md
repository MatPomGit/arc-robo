# Roadmap: MSC-HUM-P03 · Czy instrukcja montażu jest stratą czasu?

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 0.4.0, 2026-12-08. Status: IDEA_HOLD. Cel: Określenie opłacalności selektywnego korzystania z instrukcji montażu.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt literatury: assembly instructions, decision costs, error recovery, value of information i task graphs. | Macierz źródeł; sprawdzenie luki poza standardową teorią decyzji; decyzja GO/NO-GO. Rejestr baz, dokładnych zapytań i dat, identyfikatorów źródeł, najbliższego komparatora oraz falsyfikowalnego wkładu; samo dopasowanie tematyczne nie uzasadnia GO. | protocol/novelty.md | brak | BLOCKED | [Audyt i rekomendacja](protocol/novelty.md); decyzja GO/NO-GO właściciela nieodnotowana |
| T02 | Sformalizować graf operacji, koszt konsultacji, prawdopodobieństwo błędu i propagację kosztów poprawek. | Estymand: różnica całkowitego czasu montażu z konsultacją i poprawkami; jawne założenia o dostępnej informacji i jednostce scenariusz montażowy; z góry określona terminacja i czasowy koszt nieukończonych epizodów, wszystkie epizody w analizie. | protocol/protocol.md | T01 + GO właściciela | BLOCKED | NOT_RUN |
| T03 | Wyprowadzić próg opłacalności dla pojedynczej operacji i małego grafu. | Sprawdzenie warunku c < (p0-p1)r przy prostym modelu; dokładna enumeracja lub programowanie dynamiczne dla małych grafów. | analysis/model.py, tests/test_model.py | T02 | BLOCKED | NOT_RUN |
| T04 | Zaimplementować strategie: zawsze czytaj, nigdy nie czytaj i konsultacja adaptacyjna. | Wspólne grafy, realizacje zdarzeń i jednakowa informacja; testy zerowego kosztu, zerowej skuteczności instrukcji i drogich poprawek. | analysis/simulate.py, tests/test_simulate.py | T03 | BLOCKED | NOT_RUN |
| T05 | Pilotaż i zamrożenie topologii grafów, kosztów i scenariuszy błędów. | Uzasadnienie liczby replikacji, odseparowanie strojenia od oceny, kontrola terminacji i wykonalności montażu. | protocol/frozen.json, results/pilot.json | T04 | BLOCKED | NOT_RUN |
| T06 | Wykonać porównanie strategii dla niezależnych scenariuszy montażowych. | Czas konsultacji, czas poprawek, całkowity czas i ukończenie; wersjonowany manifest i wyniki. | results/manifest.json, results/metrics.csv | T05 | BLOCKED | NOT_RUN |
| T07 | Wyznaczyć granice opłacalności i wpływ błędnego oszacowania ryzyka. | Mapy parametrów i sparowane różnice czasu z niepewnością; granice ekstrapolacji na zachowanie człowieka, którego symulacja nie mierzy. | analysis/analyze.py, figures/ | T06 | BLOCKED | NOT_RUN |
| T08 | Opracować kompletny manuskrypt z wynikami, ograniczeniami i bibliografią; dobrać aktualny szablon TiAM po weryfikacji wymagań. | Kompilowalny PDF, podpisane rysunki z osiami i jednostkami, komplet cytowań, audyt zgodności twierdzeń z wynikami, brak fikcyjnych danych. | main.tex, references.bib, PDF | T07 | BLOCKED | NOT_RUN |
| T09 | Przeprowadzić niezależną recenzję naukową i odtworzenie obliczeń z przypiętej rewizji. | Udokumentowana zgodność metryk i rysunków, usunięcie błędów blokujących, decyzja o gotowości do zgłoszenia i odrębna zgoda właściciela. | protocol/review.md, results/manifest.json | T08 | BLOCKED | NOT_RUN |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne dopuszczalne zadanie: domknąć T01. REVISE. Drugi kandydat po P01, jeśli najbliższy komparator z grafem zadań nie pokrywa proponowanego efektu. T02 pozostaje zablokowane.

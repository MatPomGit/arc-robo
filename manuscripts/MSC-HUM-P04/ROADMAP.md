# Roadmap: MSC-HUM-P04 · Nauka o produktywnym bałaganie

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 0.4.0, 2026-12-08. Status: IDEA_HOLD. Cel: Ocena kompromisu pomiędzy kosztem organizacji stanowiska i kosztem odnajdywania komponentów.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt literatury: assembly workstation design, slotting, tool retrieval, 5S i dynamic storage assignment. | Macierz źródeł i sprawdzona luka względem statycznego rozmieszczenia oraz okresowej reorganizacji; decyzja GO/NO-GO. Rejestr baz, dokładnych zapytań i dat, identyfikatorów źródeł, najbliższego komparatora oraz falsyfikowalnego wkładu; samo dopasowanie tematyczne nie uzasadnia GO. | protocol/novelty.md | brak | BLOCKED | [Audyt i rekomendacja](protocol/novelty.md); decyzja GO/NO-GO właściciela nieodnotowana |
| T02 | Zdefiniować stanowisko, miejsca, częstotliwości pobrań, koszty wyszukiwania i relokacji. | Estymand: różnica całkowitego czasu obsługi niezależnego obciążenia; rozdzielone koszty i jawny model informacji. | protocol/protocol.md | T01 + GO właściciela | BLOCKED | NOT_RUN |
| T03 | Wyprowadzić przypadki graniczne optymalnego rozmieszczenia i progu reorganizacji. | Sprawdzenie zerowych kosztów relokacji, jednorodnego popytu, statycznego rozkładu i małych układów przez enumerację. | analysis/model.py, tests/test_model.py | T02 | BLOCKED | NOT_RUN |
| T04 | Zaimplementować symulację zdarzeń dyskretnych: brak porządkowania, okresowe pełne porządkowanie, statyczny układ częstotliwościowy i adaptacja selektywna. | Zachowany bilans komponentów, identyczne żądania pobrań, brak wglądu w przyszły popyt, także dla statycznego układu częstotliwościowego; testy kosztów i zajętości. | analysis/simulate.py, tests/test_simulate.py | T03 | BLOCKED | NOT_RUN |
| T05 | Pilotaż i zamrożenie układów, horyzontów i procesów popytu. | Uzasadnienie precyzji MC; osobne sekwencje strojenia i testu; zdefiniowany koszt końcowy reorganizacji. | protocol/frozen.json, results/pilot.json | T04 | BLOCKED | NOT_RUN |
| T06 | Przeprowadzić sparowane symulacje przy różnym zróżnicowaniu i zmienności popytu. | Czas całkowity, czas pobrań, relokacji i liczba reorganizacji; kompletne wyniki i manifest. | results/manifest.json, results/metrics.csv | T05 | BLOCKED | NOT_RUN |
| T07 | Określić obszary przewagi selektywnego porządkowania. | Przedziały niepewności, mapy kosztów i analiza wrażliwości; oddzielić efekty modelu od empirycznych twierdzeń o ergonomii. | analysis/analyze.py, figures/ | T06 | BLOCKED | NOT_RUN |
| T08 | Opracować kompletny manuskrypt z wynikami, ograniczeniami i bibliografią; dobrać aktualny szablon TiAM po weryfikacji wymagań. | Kompilowalny PDF, podpisane rysunki z osiami i jednostkami, komplet cytowań, audyt zgodności twierdzeń z wynikami, brak fikcyjnych danych. | main.tex, references.bib, PDF | T07 | BLOCKED | NOT_RUN |
| T09 | Przeprowadzić niezależną recenzję naukową i odtworzenie obliczeń z przypiętej rewizji. | Udokumentowana zgodność metryk i rysunków, usunięcie błędów blokujących, decyzja o gotowości do zgłoszenia i odrębna zgoda właściciela. | protocol/review.md, results/manifest.json | T08 | BLOCKED | NOT_RUN |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne dopuszczalne zadanie: domknąć T01. NO-GO dla pierwotnego zakresu, REVISE/HOLD dla proponowanego porównania decyzji relokacji z niepewnością kosztów korekty. Audyt uzupełniono w [protocol/novelty.md](protocol/novelty.md); manuskrypt 0.3.0 zawiera model i plan, nie wyniki. T02 pozostaje zablokowane do decyzji GO.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T09 PASS | BLOCKED |
| PUB2 | Przygotować kompletny pakiet dla redakcji na podstawie odbioru T09. | Dowód odbioru T09 na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T09 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

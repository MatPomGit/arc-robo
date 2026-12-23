# Roadmap: MSC-HUM-P05 · Paradoks leniwego robota

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 0.5.0, 2026-12-23. Status: IDEA_HOLD. Cel: Określenie, kiedy celowa bezczynność poprawia efektywność zautomatyzowanego montażu.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt literatury: strategic idling, non-work-conserving policies, batching, setup-dependent scheduling i robotic assembly. | Macierz źródeł; wykazać odrębność od znanych reguł grupowania zleceń; decyzja GO/NO-GO. Rejestr baz, dokładnych zapytań i dat, identyfikatorów źródeł, najbliższego komparatora oraz falsyfikowalnego wkładu; samo dopasowanie tematyczne nie uzasadnia GO. | protocol/novelty.md | brak | BLOCKED | [Audyt i rekomendacja](protocol/novelty.md); decyzja GO/NO-GO właściciela nieodnotowana |
| T02 | Zdefiniować proces napływu zleceń, typy operacji, przezbrojenia, koszt oczekiwania i ograniczenia opóźnień. | Estymand: różnica średniego kosztu na ukończone zlecenie; jednostka replikacja; określony sposób rozliczenia nieukończonych zleceń i stabilności kolejki. | protocol/protocol.md | T01 + GO właściciela | BLOCKED | NOT_RUN |
| T03 | Wyprowadzić analityczne przypadki graniczne i dokładne harmonogramy dla małych instancji. | Kontrola zerowego kosztu przezbrojenia, zerowego kosztu oczekiwania i pojedynczej klasy; orakl offline oznaczony jako uprzywilejowany dolny limit, nie uczciwy komparator online. | analysis/model.py, tests/test_scheduling.py | T02 | BLOCKED | NOT_RUN |
| T04 | Zaimplementować symulator zdarzeń i strategie: natychmiastowe uruchomienie, grupowanie z limitem czasu oraz oczekiwanie zależne od stanu. | Identyczne strumienie zleceń; brak dostępu do przyszłości; testy bilansu kolejki, zdarzeń jednoczesnych i blokady głodzenia. | analysis/simulate.py, tests/test_simulate.py | T03 | BLOCKED | NOT_RUN |
| T05 | Pilotaż i zamrożenie scenariuszy, intensywności napływu i rozkładów czasów. | Uzasadnienie liczby replikacji i horyzontu; domyślnie skończony workload z opróżnieniem kolejki; alternatywa stacjonarna wymaga reguł stabilności, rozgrzewki i rozliczenia nieukończonych zleceń; limity opóźnienia zamrożone przed testem. | protocol/frozen.json, results/pilot.json | T04 | BLOCKED | NOT_RUN |
| T06 | Wykonać porównanie strategii na niezależnych strumieniach zleceń. | Koszt, przepustowość, opóźnienie p95, liczba przezbrojeń i ewentualne naruszenia limitów; manifest i komplet metryk. | results/manifest.json, results/metrics.csv | T05 | BLOCKED | NOT_RUN |
| T07 | Wyznaczyć obszary opłacalności oraz kompromis koszt–opóźnienie. | Sparowane różnice kosztów z niepewnością, wykres Pareto i analiza wrażliwości na natężenie napływu i koszty przezbrojeń; bez twierdzeń o fizycznym robocie. | analysis/analyze.py, figures/ | T06 | BLOCKED | NOT_RUN |
| T08 | Opracować kompletny manuskrypt z wynikami, ograniczeniami i bibliografią; dobrać aktualny szablon TiAM po weryfikacji wymagań. | Kompilowalny PDF, podpisane rysunki z osiami i jednostkami, komplet cytowań, audyt zgodności twierdzeń z wynikami, brak fikcyjnych danych. | main.tex, references.bib, PDF | T07 | BLOCKED | NOT_RUN |
| T09 | Przeprowadzić niezależną recenzję naukową i odtworzenie obliczeń z przypiętej rewizji. | Udokumentowana zgodność metryk i rysunków, usunięcie błędów blokujących, decyzja o gotowości do zgłoszenia i odrębna zgoda właściciela. | protocol/review.md, results/manifest.json | T08 | BLOCKED | NOT_RUN |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne dopuszczalne zadanie: domknąć T01. NO-GO w obecnej postaci. Celowe oczekiwanie dla grupowania zleceń ma silne precedensy. T02 pozostaje zablokowane.

Uzupełnienie T01: [model i porównanie](main.tex), [matryca źródeł](protocol/novelty.md). Rekomendacja REVISE/HOLD; pełnotekstowa weryfikacja najbliższych metod online i decyzja właściciela przed T02. Bez zmiany stanów tabeli.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T09 PASS | BLOCKED |
| PUB2 | Przygotować kompletny pakiet dla redakcji na podstawie odbioru T09. | Dowód odbioru T09 na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T09 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

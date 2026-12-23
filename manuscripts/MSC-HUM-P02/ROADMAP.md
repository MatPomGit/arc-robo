# Roadmap: MSC-HUM-P02 · Problem zaginionej skarpetki

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 0.4.0, 2026-12-08. Status: IDEA_HOLD. Cel: Optymalizacja kompletowania par elementów przy brakach i niejednoznacznych deskryptorach.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt literatury: partial matching, assignment with rejection, record linkage, kitting i pair matching. | Macierz źródeł; sprawdzenie nowości poza algorytmem węgierskim i prostym dodaniem węzłów fikcyjnych; decyzja GO/NO-GO. Rejestr baz, dokładnych zapytań i dat, identyfikatorów źródeł, najbliższego komparatora oraz falsyfikowalnego wkładu; samo dopasowanie tematyczne nie uzasadnia GO. | protocol/novelty.md | brak | BLOCKED | [Audyt i rekomendacja](protocol/novelty.md); decyzja GO/NO-GO właściciela nieodnotowana |
| T02 | Zdefiniować generator partii z ukrytymi identyfikatorami par, brakami i zaszumionymi deskryptorami. | Koszt błędnej pary i odrzucenia, jednostka partia, estymand: różnica kosztu partii; niezależna prawda referencyjna. | protocol/protocol.md | T01 + GO właściciela | BLOCKED | NOT_RUN |
| T03 | Sformalizować dopuszczalne dopasowania i koszt pozostawienia elementu bez pary. | Dla ogólnego zbioru użyć nieskierowanego dopasowania o rozłącznych krawędziach; model dwudzielny wyłącznie przy rzeczywistym podziale klas. Enumeracja małych przypadków weryfikuje optimum funkcji obserwowalnej; odrębny orakl z prawdziwymi parami stanowi uprzywilejowaną dolną granicę kosztu. | analysis/model.py, tests/test_matching.py | T02 | BLOCKED | NOT_RUN |
| T04 | Porównać dopasowanie zachłanne, dopasowanie maksymalnej liczności z optymalizacją wspólnej punktacji obserwowalnej oraz globalne dopasowanie z opcjonalnym odrzuceniem. | Wspólny graf dopuszczalnych krawędzi i punktacja; rozliczyć strukturalnie niesparowane elementy. Testy partii nieparzystych, grafów bez doskonałego dopasowania, duplikatów i pustych zbiorów. | analysis/simulate.py, tests/test_simulate.py | T03 | BLOCKED | NOT_RUN |
| T05 | Pilotaż i zamrożenie zakresów braków, szumu, podobieństwa i wielkości partii. | Liczba replikacji uzasadniona precyzją MC; jawna kalibracja progów bez użycia partii testowych. | protocol/frozen.json, results/pilot.json | T04 | BLOCKED | NOT_RUN |
| T06 | Wykonać sparowany benchmark niezależnych partii. | Koszt całkowity, błędne i odzyskane pary, odrzucenia, czas obliczeń; manifest i komplet surowych metryk. | results/manifest.json, results/metrics.csv | T05 | BLOCKED | NOT_RUN |
| T07 | Ocenić granice użyteczności dopasowania globalnego i próg odrzucenia. | Przedziały niepewności dla różnic kosztów, analiza wrażliwości i skalowania; oddzielić model ilustracyjny skarpetek od rzeczywistych procesów przemysłowych. | analysis/analyze.py, figures/ | T06 | BLOCKED | NOT_RUN |
| T08 | Opracować kompletny manuskrypt z wynikami, ograniczeniami i bibliografią; dobrać aktualny szablon TiAM po weryfikacji wymagań. | Kompilowalny PDF, podpisane rysunki z osiami i jednostkami, komplet cytowań, audyt zgodności twierdzeń z wynikami, brak fikcyjnych danych. | main.tex, references.bib, PDF | T07 | BLOCKED | NOT_RUN |
| T09 | Przeprowadzić niezależną recenzję naukową i odtworzenie obliczeń z przypiętej rewizji. | Udokumentowana zgodność metryk i rysunków, usunięcie błędów blokujących, decyzja o gotowości do zgłoszenia i odrębna zgoda właściciela. | protocol/review.md, results/manifest.json | T08 | BLOCKED | NOT_RUN |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne dopuszczalne zadanie: domknąć T01. NO-GO w obecnej postaci. Zachować HOLD i zawęzić pytanie przed powrotem do T01. T02 pozostaje zablokowane.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T09 PASS | BLOCKED |
| PUB2 | Przygotować kompletny pakiet dla redakcji na podstawie odbioru T09. | Dowód odbioru T09 na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T09 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

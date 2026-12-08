# Roadmap: MSC-HUM-P01 · Paradoks nadmiarowej śrubki

Właściciel naukowy: Mateusz Pomianek (MatPomGit). Wersja planu 1.2.0, 2026-12-08. Status: DRAFT, po wykonaniu obliczeń. Cel: Ocena kosztu decyzji o kontroli kompletności montażu przy niepewnym bilansie części.

Źródła zakresu: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). Niniejszy plik jest kanonicznym rejestrem wykonawczym. Wszystkie ścieżki artefaktów w tabeli są docelowymi ścieżkami w obrębie manuskryptu; katalogi tworzy się dopiero podczas realizacji odpowiednich zadań.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Planowany artefakt | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Audyt nowości i wykonalności | Zawężono wkład do nierozróżnialności i wartości dodatkowego odczytu; GO właściciela. Pełny tekst najbliższego komparatora pozostaje do sprawdzenia przed zgłoszeniem. | protocol/novelty.md | brak | PASS | [Audyt i zakres GO](protocol/novelty.md) |
| T02 | Formalizacja i protokół | Bilans, straty, sygnał, komparatory i kontrasty zdefiniowane. | protocol/protocol.md | T01 | PASS | [Protokół](protocol/protocol.md) |
| T03 | Decyzja warunkowa i kontrola analityczna | Niezależna enumeracja małych drzew i przypadki graniczne. | analysis/model.py, tests/test_model.py | T02 | PASS | [Testy modelu](tests/test_model.py) |
| T04 | Silnik i wspólne scenariusze | Pięć reguł ocenianych na identycznych stanach. Bez losowania. | analysis/simulate.py | T03 | PASS | [Skrypt](analysis/simulate.py) |
| T05 | Kontrola analityczna i zamrożenie siatki | Siatka zapisana przed główną enumeracją; suma dokładna zastępuje planowane Monte Carlo. | protocol/frozen.json | T04 | PASS | [Konfiguracja](protocol/frozen.json) |
| T06 | Wykonanie sparowanej oceny | Wykonano 1944 wiersze parametryczne w dwóch trybach priory. | results/manifest.json, results/metrics.csv.gz | T05 | PASS | [Manifest](results/manifest.json) |
| T07 | Opłacalność i odporność | Granica ceny, mapa pogorszeń i ścisły rozkład nadwyżki kosztu na decyzje o odczycie i o alarmie. Zamrożona siatka bez zmian. | main.tex, results/manifest.json | T06 | PASS | [Wyniki i przypadki](results/diagnostics-v1.1.0.json) |
| T08 | Manuskrypt z wynikami i kontrola PDF | Źródło v1.2.0, dwie ryciny, trzy tabele i przykłady montażowe; eksport CI i kontrola wizualna wykonane. Format TiAM po odbiorze naukowym. | main.tex, PDF (artefakt CI) | T07 | PASS | [CI #135](https://github.com/MatPomGit/arc-robo/actions/runs/48003471380), [dowód odbioru technicznego](protocol/review.md) |
| T09 | Niezależny odbiór naukowy | Odtworzenie na przypiętej rewizji, sprawdzenie pełnego tekstu Caputo i decyzja o gotowości. | protocol/review.md | T08 | HOLD | [Pakiet odbioru](protocol/review.md) |

## Bramki i zasady wykonania

- T01: decyzja GO/NO-GO musi wynikać z udokumentowanej nowości, wykonalności i akceptacji właściciela. Przy NO-GO zachować HOLD i udokumentować ewentualną zmianę zakresu; nie uruchamiać badania.
- T02–T05: zamrozić protokół przed głównym eksperymentem; rozdzielić pilotaż i strojenie od oceny. Python, lokalne środowisko, zero-spend, syntetyczne dane, bez uczestników i aparatury. Wersjonować zależności i ziarna.
- T06–T09: raportować także wyniki zerowe i niekorzystne. Dowód zadania zawiera rzeczywistą ścieżkę, SHA oraz wynik testu lub odbioru. Zgłoszenie artykułu i publikacja Pages wymagają osobnej zgody.
- Issues służą wyłącznie konkretnym usterkom, blokadom i wspólnym zależnościom. E0–E8 opisuje wykonanie zadania, nie zastępuje jego ID.

Następne zadanie: T09, ponowny niezależny odbiór wkładu i rozstrzygnięcie porównania z Caputo przed konwersją do formatu TiAM. T08 zakończono technicznie; PDF pozostaje artefaktem CI, bez zgłoszenia i publikacji.

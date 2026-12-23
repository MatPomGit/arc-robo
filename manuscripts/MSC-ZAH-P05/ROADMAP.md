# Roadmap: MSC-ZAH-P05 · Naturalność ruchu robota a niesamowitość

Plan prospektywny IDEA_HOLD, rewizja 2026-12-23. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów; Issues tylko dla konkretnych blokad, usterek i wspólnych zależności. Źródła: [study.md](study.md), [main.tex](main.tex). Odrębność: trafność zewnętrzna HRI, nie ponowna mapa psychologiczna ARC Neuro. Faza fizyczna warunkowa; rozpocząć od legalnych gotowych nagrań, bez ruchu G1.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Ocenić nowość, prawa do filmów i dostępność aparatury; ustalić odrębność od ARC XR i Neuro. | Macierz źródeł, licencji i GO/NO-GO. | brak | NOT_RUN | [Rekonesans i zawężenie](protocol/novelty.md); prawa i decyzja GO nadal NOT_RUN. |
| T02 | Zaprojektować kontrast naturalności ruchu × ucieleśnienia (syntetyczne wideo vs fizyczny robot); wybrać główny punkt końcowy niesamowitości lub akceptacji, drugi jako wspierający; zaufanie jako wynik dodatkowy, jeśli uzasadnione. | Protokół interakcji, kontrola sceny i kinematyki, plan mocy i wielokrotności. | T01 GO i decyzja właściciela | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T03 | Przygotować sparowane legalne filmy i syntetyczne odpowiedniki; kontrolować trajektorie, tempo i scenę; bez uruchamiania robota. | Manifest bodźców, prawa, wersje i kontrola równoważności. | T02 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T04 | Sprawdzić artefakty i rozróżnialność naturalności; pilotaż ocen tylko po zgodach. Faza fizyczna wymaga osobnej kwalifikacji bezpieczeństwa i kalibracji. | Raport GO/NO-GO osobno dla nagrań i fazy fizycznej. | T03 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T05 | Przeprowadzić wyłącznie zatwierdzoną fazę; fizyczna ekspozycja lub sterowanie pozostaje zablokowane bez odrębnej autoryzacji. | Zgody, manifest danych, log procedury i odstępstwa. | T04 GO i wymagane zgody | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T06 | Oszacować interakcję naturalności i ucieleśnienia z niepewnością; jeśli faza fizyczna niedostępna, ograniczyć wnioski do nagrań. | Skrypt Python, kontrasty, ograniczenia i raport braków. | T05 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T07 | Zredagować manuskrypt bez przypisywania wynikom wideo walidacji fizycznej. | PDF, audyt dowodów i decyzja właściciela. | T06 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |

Następne zadanie: T01, domknąć prawa, dostępność pełnego zestawu bodźców i ocenę wkładu. Szkic 0.2.0 przedstawia propozycję metody, nie ukończenie T02 ani protokół zamrożony. Zachować HOLD; GO nie jest zgodą na rekrutację, sterowanie robotem ani publikację.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T07 PASS | BLOCKED |
| PUB2 | Zakończyć niezależny odbiór naukowy oraz przygotować kompletny pakiet dla redakcji. | Recenzja i odtworzenie dowodów na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T07 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

# Roadmap: MSC-ZAH-P05 · Naturalność ruchu robota a niesamowitość

Plan prospektywny IDEA_HOLD. ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów; Issues tylko dla konkretnych blokad, usterek i wspólnych zależności. Źródła: [study.md](study.md), [main.tex](main.tex). Odrębność: trafność zewnętrzna HRI, nie ponowna mapa psychologiczna ARC Neuro. Faza fizyczna warunkowa; rozpocząć od legalnych gotowych nagrań, bez ruchu G1.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Ocenić nowość, prawa do filmów i dostępność aparatury; ustalić odrębność od ARC XR i Neuro. | Macierz źródeł, licencji i GO/NO-GO. | brak | NOT_RUN | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T02 | Zaprojektować kontrast naturalności ruchu × ucieleśnienia (syntetyczne wideo vs fizyczny robot); wybrać główny punkt końcowy niesamowitości lub akceptacji, drugi jako wspierający; zaufanie jako wynik dodatkowy, jeśli uzasadnione. | Protokół interakcji, kontrola sceny i kinematyki, plan mocy i wielokrotności. | T01 GO i decyzja właściciela | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T03 | Przygotować sparowane legalne filmy i syntetyczne odpowiedniki; kontrolować trajektorie, tempo i scenę; bez uruchamiania robota. | Manifest bodźców, prawa, wersje i kontrola równoważności. | T02 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T04 | Sprawdzić artefakty i rozróżnialność naturalności; pilotaż ocen tylko po zgodach. Faza fizyczna wymaga osobnej kwalifikacji bezpieczeństwa i kalibracji. | Raport GO/NO-GO osobno dla nagrań i fazy fizycznej. | T03 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T05 | Przeprowadzić wyłącznie zatwierdzoną fazę; fizyczna ekspozycja lub sterowanie pozostaje zablokowane bez odrębnej autoryzacji. | Zgody, manifest danych, log procedury i odstępstwa. | T04 GO i wymagane zgody | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T06 | Oszacować interakcję naturalności i ucieleśnienia z niepewnością; jeśli faza fizyczna niedostępna, ograniczyć wnioski do nagrań. | Skrypt Python, kontrasty, ograniczenia i raport braków. | T05 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T07 | Zredagować manuskrypt bez przypisywania wynikom wideo walidacji fizycznej. | PDF, audyt dowodów i decyzja właściciela. | T06 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |

Następne zadanie: T01, po odczycie istniejących dowodów i Issues. Zachować HOLD; GO nie jest zgodą na rekrutację, sterowanie robotem ani publikację.

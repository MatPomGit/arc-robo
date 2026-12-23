# Roadmap: MSC-RVI-P09 · Ujawnianie dowodów zakończenia inspekcji

Plan prospektywny, NEW_CROSS_PROGRAM_IDEA_HOLD. Źródła: [study.md](study.md), [main.tex](main.tex). ROADMAP.md jest kanonicznym rejestrem zadań, statusów i dowodów; nie zakładać epiku ani zgłoszeń dla etapów. Issues tylko dla konkretnych blokad, usterek i wspólnych zależności. Odróżnić od MSC-RVI-P06/P08 i MSC-HRI-P08; wynik dotyczy decyzji operatora, nie jakości kamery ani skuteczności robota.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód ukończenia |
| --- | --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość, dostępność legalnych fixture RVI i odrębność wyniku operatora. | Macierz źródeł, praw do danych i decyzja GO/NO-GO. | brak | NOT_RUN | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T02 | Zamrozić kontrast raportu dowodowego z kontrolą o równoważnej objętości; porównać komunikat deklaratywny, binarny i dowodowy. Główny wynik: odsetek fałszywych akceptacji nieukończonych misji. | Estymand, niezależna prawda referencyjna, jednostka uczestnik × misja, margines non-inferiority dla poprawnych akceptacji, zgoda autora. | T01 GO i decyzja właściciela | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T03 | Zbudować wersjonowane przypadki kompletne, niekompletne i błędnego obiektu oraz przeglądarkowy viewer offline; rejestrować decyzje, czas i pewność. | Manifest prawdy niezależnej od raportu, testy generatora i losowania. | T02 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T04 | Zweryfikować etykiety, równoważność objętości raportu i zrozumiałość; po zgodach pilotaż wariancji uczestników i przypadków. | Raport GO/NO-GO, analiza mocy lub precyzji, plan wykluczeń. | T03 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T05 | Po zatwierdzeniu protokołu wykonać randomizowane badanie decyzji w zrównoważonych niepełnych blokach bez ponownego pokazywania tej samej misji jednej osobie. | Zgody, manifest przypadków, log randomizacji i odchylenia; bez ruchu fizycznego robota. | T04 GO i wymagane zgody | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T06 | Dopasować model logistyczny z krzyżowymi efektami uczestnika i misji; raportować marginalną różnicę ryzyka, poprawną akceptację i wrażliwość według typu błędu. | Skrypt Python, przedziały niepewności, mianowniki i ograniczenia. | T05 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |
| T07 | Zredagować i skompilować manuskrypt; oddzielić wyniki operatora od inspekcji robota. | PDF, audyt zgodności twierdzeń z dowodami i decyzja właściciela. | T06 | BLOCKED | NOT_RUN; wskazać artefakt i SHA po weryfikacji |

Następne zadanie: T01, po odczycie istniejących dowodów i Issues. Zachować HOLD; GO nie jest zgodą na rekrutację, sterowanie robotem ani publikację.

## Dopracowanie koncepcyjne 2026-12-23

T01 nadal NOT_RUN jako pełna bramka; częściowo opracowano [audyt literatury](protocol/novelty.md) oraz formalny model i propozycję metody w main.tex. Nie zamrożono protokołu, nie wdrożono narzędzia, nie zebrano danych. Wymaga decyzji właściciela, audytu odrębności i legalności fixture; T02–T07 bez zmian.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T07 PASS | BLOCKED |
| PUB2 | Zakończyć niezależny odbiór naukowy oraz przygotować kompletny pakiet dla redakcji. | Recenzja i odtworzenie dowodów na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T07 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

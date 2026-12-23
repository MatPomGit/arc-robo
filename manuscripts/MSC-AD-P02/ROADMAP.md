# MSC-AD-P02: plan realizacji

Status: IDEA_HOLD. Właściciel naukowy: Mateusz Pomianek. Kanoniczny opis: [study.md](study.md). Nie zebrano danych, nie zatwierdzono protokołu ani publikacji.

| Zadanie | Zależność | Status | Rezultat i kryterium odbioru | Dowód |
| --- | --- | --- | --- | --- |
| T01 | brak | NOT_RUN | Przegląd literatury i wykonalności dla pytania: Czy robot korzystający z jawnej eskalacji i potwierdzania poleceń ogranicza niebezpieczne interwencje przy zachowaniu samodzielności użytkownika? Wskazać rzeczywiste źródła, wkład i odrębność oraz uzasadnić GO/NO-GO. | [Audyt T01](protocol/novelty.md), REVISE/HOLD do zatwierdzenia właściciela. |
| T02 | T01 GO | NOT_RUN | Zamrozić warunki porównania, definicję wskaźnika głównego (Niewłaściwe interwencje na zaplanowaną okazję), plan analizy, liczebność lub liczbę replikacji, kryteria wyłączeń i bramki etyczne. Uzyskać właściwą decyzję właściciela. | Brak |
| T03 | T02 | NOT_RUN | Zbudować minimalny benchmark w Pythonie, sprawdzić przypadki graniczne, powtarzalność i prawo do źródeł. Odbiór: testy na przypiętej wersji. | Brak |
| T04 | T03 | NOT_RUN | Przeprowadzić reprodukowalne porównanie metod na dopuszczonych scenariuszach i raportować niepewność. Odbiór: kompletna ewidencja i kryteria protokołu. | Brak |
| T05 | T04 | NOT_RUN | Ocenić ograniczenia i odporność wyników; zredagować manuskrypt z pełną bibliografią. Odbiór: odtwarzalne wyniki, rzetelne wnioski, przegląd i kompilacja PDF. | Brak |

Następne zadanie: odbiór T01 i decyzja GO/NO-GO właściciela. Nie rozpoczynać pomiarów ani publikacji w ramach tego etapu.

## Zgłoszenie do czasopisma

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| PUB1 | Zweryfikować zakres tematyczny, aktualne wymagania, szablon i opłaty czasopisma; potwierdzić wybór z właścicielem. | Oficjalne źródła z datą, zaakceptowany format i koszty, przestrzeganie zero-spend bez odrębnej zgody. | T05 PASS | BLOCKED |
| PUB2 | Zakończyć niezależny odbiór naukowy oraz przygotować kompletny pakiet dla redakcji. | Recenzja i odtworzenie dowodów na dokładnej wersji, poprawny PDF, źródła i wymagane oświadczenia; akceptacja autora. | PUB1 i T05 PASS | BLOCKED |
| PUB3 | Autor zgłasza zaakceptowaną wersję. | Potwierdzenie redakcji: identyfikator, data, czasopismo, dokładna wersja; status zgłoszenia odnotowany bez twierdzenia o akceptacji. | PUB2, osobna decyzja autora | BLOCKED |

# T01: Czy instrukcja montażu jest stratą czasu?

Data: 2026-12-08. Wersja pierwotnego audytu: 1.0.0. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

REVISE. Drugi kandydat po P01, jeśli najbliższy komparator z grafem zadań nie pokrywa proponowanego efektu.

To rekomendacja audytu, a nie akceptacja właściciela. Status projektu pozostaje `IDEA_HOLD`. Nie uruchomiono eksperymentu.

## Wyszukiwanie i zakres dowodów

Etap rozpoznawczy, publiczny indeks WWW, 2026-12-08. Otwierano teksty wydawców i kopie autorskie; poziom dostępu oznaczono przy odnośnikach. Włączano źródła pierwotne pokrywające mechanizm, koszt albo najsilniejszy komparator. Wyłączano duplikaty i teksty wspólne wyłącznie tematycznie. Nie jest to przegląd systematyczny ani dowód braku wcześniejszych prac.

Zapytania:

- `Derek Bock value information cost decision inspection assembly instructions use manufacturing Agrawala design effective step-by-step assembly instructions full text`
- `Howard information value theory 1966 full text value of information cost decision consultation`
- `"assembly" "assistance" "POMDP" assistance human assembly task predictive components shared plan research`

## Macierz źródeł

| Źródło i lokalizator | Znaczenie dla zakresu i granice przeniesienia |
| --- | --- |
| [Agrawala i in. (2003)](https://users.cs.northwestern.edu/~ago820/cs395/Papers/W03_NPR/Agrawala_2003.pdf), sekcje o badaniu poznawczym i planowaniu kolejności montażu | Wkład dotyczy projektowania i automatycznego generowania instrukcji z uwzględnieniem struktury montażu. Sam graf kolejności bądź poprawa wydajności dzięki instrukcji nie stanowi luki. |
| [Howard (1966)](https://ieeexplore.ieee.org/abstract/document/4082064), [przedruk w zbiorze Decision Analysis](https://gwern.net/doc/statistics/decision/1983-howard-readingsondecisionanalysis-v2.pdf#page=313), część o wartości informacji | Wartość informacji jako ramy dla decyzji przy kosztownej konsultacji; sam próg kosztowy nie jest nowością. Jeśli konsultacja bezpośrednio zmienia prawdopodobieństwo błędu, jest też interwencją, a nie wyłącznie sygnałem. |
| [Mangin, Roncone i Scassellati (2022)](https://arxiv.org/pdf/1710.11194), sekcje 3.1–3.2 | Hierarchiczna reprezentacja montażu i planowanie pomocy w warunkach niepewności. Najbliższe podejście strukturalne. Aby odróżnić projekt, trzeba ograniczyć działanie do konsultacji instrukcji i wykazać dodatkową wartość po uwzględnieniu dalszych poprawek. |

## Ocena wkładu i wykonalności

W niezależnym kroku z kosztem poprawki $R$ opłacalność konsultacji sprowadza się do porównania $c$ z $(p_0-p_1)R$, gdzie $p_0$ i $p_1$ oznaczają ryzyko bez konsultacji i z konsultacją. W grafie oczekiwana strata powinna zależeć od propagacji błędu i odzyskiwania stanu. Prosty przypadek rozróżniający: dwa kroki o tym samym ryzyku lokalnym, lecz tylko jeden jest warunkiem wykonania dalszych operacji.

**Próba obalająca:** porównać próg lokalny z regułą zależną od wpływu błędu na operacje dalsze, a przy małych grafach także z dokładnym programowaniem dynamicznym. Wszystkie reguły działają na tych samych obserwacjach i rozliczają koszt konsultacji, poprawek i przerwanych epizodów. Kontrola ujemna: graf rozłączny z niezależnymi kosztami i bez wspólnego budżetu; w tym przypadku reguła grafowa powinna sprowadzić się do lokalnej. Przed GO należy sprawdzić, czy polityka kosztu konsultacji i propagacji poprawek stanowi odrębne zadanie względem Mangina i prac cytujących.

Wykonalność: skończony graf i dokładne rozwiązanie dla kilku operacji nie wymagają aparatury. Wartości czasu i wpływu konsultacji są parametrami scenariusza, a nie pomiarami zachowania ludzi.


## Uzupełnienie 2026-12-23 (1.1.0)

Rekonesans tekstów pierwotnych i wskazanych sekcji: [Agrawala i in. (2003), s. 828–829, sekcja 2](https://users.cs.northwestern.edu/~ago820/cs395/Papers/W03_NPR/Agrawala_2003.pdf), [Howard (1966), s. 22–26, przedruk rozdz. 39](https://gwern.net/doc/statistics/decision/1983-howard-readingsondecisionanalysis-v2.pdf), [Mangin i in. (2022), sekcja 3.1–3.2](https://arxiv.org/pdf/1710.11194), [Smith i Eppinger (1997), s. 276–293, model WTM](https://stuff.mit.edu/people/eppinger/pdf/Smith_MS_Mar1997.pdf), [Maier i in. (2024), sekcje 4.3–4.4](https://link.springer.com/article/10.1007/s11740-024-01280-4). DOI w references.bib. Kwerenda publicznego indeksu WWW (rozpoznawcza): `assembly instructions adaptive manual assembly assistance when needed study work instructions`; `assembly instruction consultation rework decision model assembly human instruction`; `engineering rework task dependency design structure matrix Smith Eppinger iteration model 1997 task dependencies pdf`.

| Źródło dodatkowe | Dowód i granica wnioskowania |
| --- | --- |
| Smith i Eppinger (1997), DOI 10.1287/mnsc.43.3.276, model WTM | Propagacja poprawek w zadaniach projektowych ma silny precedens. Proponowany model DAG dotyczy jednokrotnego zbioru poprawek w montażu, nie iteracji projektowania. Weryfikacja: dostęp do stron 1, 4 i 16 autorskiej kopii. |
| Maier i in. (2024), DOI 10.1007/s11740-024-01280-4, sekcje 4.3–4.4 | Zmienna szczegółowość instrukcji w pilotażu i stała w badaniu głównym. Zmiana wsparcia nie jest nowością; łączny koszt epizodu to inny wynik niż pomiar uczenia. |
| Bannat i in. (2008), Towards Optimal Worker Assistance | Istotny tytuł dodatkowego komparatora, znaleziony w indeksie. Nie potwierdzono pełnego tekstu w repozytorium wydawcy/autora; nie używano do twierdzeń ani bibliografii. |

Wkład do rozważenia: mierzalna różnica między progiem lokalnym, regułą grafową z addytywnym kosztem następców i regułą z poprawkami rozliczanymi jako suma po unii operacji. Manuskrypt zawiera model warunkowego kosztu oraz analityczny przykład dwóch operacji. Przykład jest konsekwencją przyjętych założeń, nie wynikiem pomiaru ani benchmarku. Porównanie ma zweryfikować wielkość przewagi, koszt błędnej kalibracji oraz lukę wobec enumeracji. Kryterium niezależnych węzłów stanowi kontrolę ujemną.

**Rekomendacja: REVISE z konkretnym zawężeniem wkładu.** Nie ma podstaw do twierdzenia o bezwzględnej nowości. Status IDEA_HOLD i blokada T02–T09 pozostają; T01 wymaga decyzji właściciela. Nie wykonano eksperymentu, nie zamrożono protokołu, nie rozpoczęto rekrutacji. Przed GO domknąć porównanie z Bannat i in. oraz pracami cytującymi Mangina; ocenić wartość porównawczą, nie sam brak podobnej metody.

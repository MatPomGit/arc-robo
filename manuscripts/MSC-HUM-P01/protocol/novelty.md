# T01: Paradoks nadmiarowej śrubki

Data: 2026-12-08. Wersja audytu: 1.2.1. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

GO właściciela z 2026-12-08 do obliczeń dla zawężonego zakresu. Porównanie z pełnym tekstem Caputo i in. wykonano 2026-12-08; szczegóły i granice wnioskowania podano w macierzy źródeł i końcowym uzupełnieniu.

GO obejmuje model i badanie obliczeniowe. To nie jest twierdzenie o pierwszeństwie, odbiór naukowy ani zgoda na zgłoszenie artykułu.

## Wyszukiwanie i zakres dowodów

Etap rozpoznawczy, publiczny indeks WWW, 2026-12-08. Otwierano teksty wydawców i kopie autorskie; poziom dostępu oznaczono przy odnośnikach. Włączano źródła pierwotne pokrywające mechanizm, koszt albo najsilniejszy komparator. Wyłączano duplikaty i teksty wspólne wyłącznie tematycznie. Nie jest to przegląd systematyczny ani dowód braku wcześniejszych prac.

Zapytania:

- `Bayesian inspection cost prior imperfect inspection production assembly kitting errors poka yoke assembly source verification primary paper`
- `assembly kitting errors Fager Hanson Medbo Johansson kit preparation errors industrial cases`
- `Caputo Pelagagge Salini kitting error quality cost inspection event trees full text university 2017`
- `"Modelling human errors and quality issues in kitting" "Caputo" pdf 10.1016/j.cie.2017.04.004 fulltext university repository`
- `"Modeling Errors in Kitting Processes for Assembly Lines Feeding" filetype:pdf Caputo Salini author event trees`

## Macierz źródeł

| Źródło i lokalizator | Znaczenie dla zakresu i granice przeniesienia |
| --- | --- |
| [Fager, Hanson, Medbo i Johansson (2021)](https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf), tabele 1–3 oraz przypadki A/B | Typy błędów i powiązania z przygotowaniem zestawów, w tym niewłaściwy komponent, liczba i pozycja. Wspiera dobór rodzajów błędów, nie dostarcza estymat prawdopodobieństwa dla proponowanego bilansu. |
| [Caputo, Pelagagge i Salini (2017)](https://www.sciencedirect.com/science/article/abs/pii/S0360835217301353), pełny tekst wydawcy, DOI `10.1016/j.cie.2017.04.004`, sekcje 2–5, s. 494–505 | Model kosztu błędów i poprawek w przygotowaniu i dostawie zestawu. W sekcji 3.2 wyłączono nadmiarowy niezamówiony typ części, odróżniając go od nadmiernej liczebności wymaganego typu. Nie zidentyfikowano odpowiednika warunkowej akwizycji po bilansie netto ani oceny polityki przy rozdzieleniu prioru projektowego i rozkładu oceny. |

## Ocena wkładu i wykonalności

Własny wkład aplikacyjny stanowi analiza odwrócenia porównań kosztowych przy błędnej specyfikacji prioru oraz diagnostyczny podział nadwyżki kosztu względem skalibrowanej polityki; granica identyfikowalności i klasyczna wartość informacji są podstawami modelu. Już model deterministyczny daje kolizję: dla $L=S+M-D$, stany $(S,M,D)=(0,0,0)$ i $(0,1,1)$ mają $L=0$, choć tylko drugi oznacza pominiętą operację. Analogicznie $L=1$ oznacza zarówno pojedynczą zapasową część $(1,0,0)$, jak i pojedyncze pominięcie $(0,1,0)$. Jeżeli rozkłady obserwacji zależą wyłącznie od $L$, warunkowo niezależne powtórzenia tego samego pomiaru mogą poprawić ocenę wartości $L$, ale nie rozróżnią stanów o wspólnym $L$. Przy znanych priorach i rozkładach można klasyfikować ryzyko, lecz nie rozpoznać stanu pojedynczego montażu z samego bilansu.

Dla binarnej decyzji o zaakceptowaniu montażu, przy stracie $C_M$ za przeoczenie i $C_F$ za fałszywy alarm, najlepsze ryzyko bez dodatkowej obserwacji wynosi $r(p)=\min\{C_Mp,C_F(1-p)\}$, gdzie $p=P(M>0\mid L)$. Maksymalną ceną odczytu $Y$ przy danym $L$ jest różnica $r(p)-E[r(P(M>0\mid L,Y))\mid L]$. To granica dla określonych strat i modelu obserwacji, nie wynik empiryczny. Reguła z dodatkową informacją może się opłacić tylko wtedy, gdy jej cena mieści się poniżej tej granicy.

**Próba obalająca:** przy wspólnych scenariuszach i identycznych informacjach zestawić najlepszą skalibrowaną regułę korzystającą tylko z $L$, regułę z dodatkową informacją o wykonaniu operacji oraz zawsze/nigdy kontroluj. Porównać koszt łączny po naliczeniu ceny pomiaru, zmieniając częstość kolizji, zakłócenie priory i jakość sygnału. Wkład aplikacyjny słabnie, jeśli koszt zakupu informacji pochłania oszczędność w całej wcześniej uzasadnionej siatce. Porównanie z samym arbitralnym progiem nie wystarczy.

Wykonalność: mały model dyskretny wystarczy do dokładnej enumeracji w Pythonie, bez danych empirycznych i sprzętu. [Repozytorium autorów](https://ricerca.univaq.it/handle/11697/121611) oraz dostępne części wersji wydawcy potwierdzają analizę kosztów w łańcuchu dostarczania i poprawiania zestawów. Opisane w nich drzewo zdarzeń śledzi źródła i naprawę błędów; nasz model oblicza wartość informacji warunkowo przy wspólnym odczycie netto. Pełny tekst Caputo sprawdzono w uzupełnieniu poniżej; zakres wyszukiwania prac pokrewnych pozostaje ograniczony. Nie używać częstości z badań kittingowych jako kalibracji bez odrębnego uzasadnienia.

## Porównanie pomiaru operacji (2026-12-08)

- Wyszukiwanie: `automatic bolt screw presence detection vision assembly workstation missing screw inspection system Sensors Machines article full text MDPI assembly` oraz `manual assembly error detection part presence Industrial assembly computer vision action sequence assembly verification industrial study open access original screw`. Przeczytano części wskazane poniżej w otwartych pełnych tekstach.
- [Chen i in. (2020)](https://doi.org/10.3390/s20154208), sekcje 3–4 i 6: rozpoznawanie czynności i segmentacja produktu w celu obserwacji montażu. W P01 samo pozyskanie tego rodzaju informacji jest decyzją po odczycie bilansu; nie powielamy algorytmu wizyjnego ani ocen jego skuteczności.
- [Silva i Paladini (2025)](https://doi.org/10.3390/machines13020098), sekcja 3, Tab. 2–3 i Rys. 9: wdrożony system wizyjny dla konkretnych usterek, między innymi brakującej śruby i otworu bez gwintu. Przykład uzasadnia sens odrębnej obserwacji, ale nie jej dokładność w modelu P01.
- Najbliższe prace o kosztach kittingu i obserwacji operacji pełnią różne role. P01 bada decyzję po wspólnym odczycie netto. Na tym etapie dostęp do Caputo był częściowy; pełny tekst sprawdzono następnie w audycie v1.2.1.

## Uzupełnienie audytu dla v1.2.0 (2026-12-08)

- Di Francesco, Chryssanthopoulos, Faber i Bharadwaj (2021), [pełny tekst HTML](https://doi.org/10.1017/dce.2021.18), sekcja 2.2, równania 4–5 i rys. 1: wspólna optymalizacja inspekcji i decyzji terminalnej oraz wartość informacji; sekcja 3: modelowanie niedoskonałej informacji; sekcja 4: przykład korozji. Stanowi precedens metodologiczny, a nie kalibrację modelu montażowego. Wkład P01 ograniczono do analizy odwrócenia porównań kosztowych dla bilansu części i ustalonego niedopasowania prioru; dekompozycja jest tożsamością diagnostyczną, nie nowym twierdzeniem.
- Powtórne sprawdzenie DOI Caputo: [L'Aquila](https://ricerca.univaq.it/handle/11697/121611) udostępnia abstrakt, a [Roma Tre](https://iris.uniroma3.it/handle/11590/318222) opis bibliograficzny; oba wskazują brak załączonego pełnego tekstu. Wydawca udostępnia indeksowane fragmenty. Status: PARTIAL; brak podstaw do rozstrzygnięcia pierwszeństwa. Odbiór porównania na poziomie reguły akwizycji pozostaje otwarty. W tekście jawnie opisano zakres dostępnych dowodów.

## Odbiór pełnego tekstu Caputo i in. (v1.2.1, 2026-12-08)

Źródło: Caputo, A. C., Pelagagge, P. M., & Salini, P. (2017). Modelling human errors and quality issues in kitting processes for assembly lines feeding. Computers & Industrial Engineering, 111, 492–506. DOI: [10.1016/j.cie.2017.04.004](https://doi.org/10.1016/j.cie.2017.04.004). Pełny 15-stronicowy PDF wydawcy dostarczony przez właściciela do analizy. Nie kopiowano pliku wydawcy do publicznego repozytorium.

| Lokalizacja | Dowód i rozróżnienie |
| --- | --- |
| Sekcja 2, s. 494–495 | THERP i drzewa zdarzeń do szacowania częstości błędów i kosztów całego procesu; błędy montażu poza zależnymi od sposobu podawania części zasadniczo poza zakresem. |
| Sekcja 3.2, s. 496–497, tabela 1 | Nadmiarowy niezamówiony typ części wyłączony z modelu; autorzy wyraźnie odróżniają go od nadmiernej liczebności wymaganego typu, którą obejmuje E5. Nie należy utożsamiać wyłączonego typu części z zapasową śrubą tego samego typu. P01 modeluje wspólny bilans zapasu, pominięcia i straty. |
| Sekcja 3.3, s. 497–499, rys. 2, równania 1–8 | Prawdopodobieństwa awarii i korekty, w tym wykonania oraz skuteczności kontroli; brak decyzji o zakupie informacji warunkowanej obserwowanym bilansem netto. |
| Sekcje 3.6–3.7, s. 500–502, rys. 3, równania 10–24 | Detekcja i korekta błędów w sekwencji logistycznej; koszt oczekiwany skutków procesu. Model nie wyznacza progu ceny dodatkowej obserwacji po odczycie netto. |
| Sekcja 4, s. 502–504, tabele 6–7, rys. 4–5 | Zmiana czynników PSF i kosztów jakości; nie rozdzielono rozkładu używanego do projektowania reguły i rozkładu oceny jej ryzyka. |
| Sekcja 5, s. 505 | Autorzy podkreślają ograniczenia estymacji częstości i potrzebę walidacji empirycznej. P01 pozostaje modelem syntetycznym i nie przejmuje ich wartości liczbowych jako danych kalibracyjnych. |

B01: PASS w zakresie wskazanego precedensu. Pełny tekst nie ujawnił odpowiednika łącznego ujęcia bilansu, selektywnego zakupu informacji i oceny niedopasowania prioru. Nie jest to dowód globalnego pierwszeństwa. Metoda decyzyjna jest klasyczna, a dekompozycja stanowi tożsamość; wkład P01 jest aplikacyjny i ograniczony do konkretnego modelu. Nie stwierdzono potrzeby zmiany siatki ani nowych obliczeń z powodu tego źródła. Niezależny odbiór ostatecznej rewizji pozostaje osobną bramką.

## Uzupełnienie porównania dla v1.4.0 (2026-12-08)

- [Verduzco, Villalobos i Vega (2001)](https://doi.org/10.1016/S0278-6125(01)80016-9): metadane i abstrakt w repozytorium ASU; alokacja kontroli wizyjnej pod ograniczeniem czasu, maksymalizacja informacji. Pełny tekst niezweryfikowany.
- [Kakade, Valenzuela i Smith (2004)](https://doi.org/10.1080/00207540410001704014): metadane i dostępny opis wydawcy; alokacja wysiłku kontroli w kolejnych etapach montażu. Dostęp do pełnego tekstu zablokowany; bez roszczenia braku pokrycia metodologicznego.
- [Moliner-Heredia i in. (2021)](https://doi.org/10.3390/s21227524): pełny tekst HTML, sekcje 4 i 5.1–5.2, równania 6–11; sekwencyjny wybór pomiarów po wykryciu rozregulowania, aktualizacja bayesowska i redukcja entropii. P01 stosuje redukcję oczekiwanej straty, nie entropii.
- [Verna i in. (2021)](https://doi.org/10.1007/s11740-021-01067-x): pełny tekst HTML, abstrakt i sekcje 2.1–2.2; mapy porównujące skuteczność i koszt strategii, prawdopodobieństwa defektów stanowisk. P01 analizuje warunkową decyzję po wspólnym bilansie, z oddzielnym rozkładem oceny.

Zakres porównania jest ograniczony do sprawdzonych fragmentów. Cztery prace potwierdzają precedensy selektywnej i informacyjnej inspekcji; nie dowodzą globalnego pierwszeństwa P01. Wymagany odbiór pełnych tekstów dwóch pierwszych prac przed końcowym rozstrzygnięciem nowości.

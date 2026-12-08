# T01: Paradoks nadmiarowej śrubki

Data: 2026-12-08. Wersja audytu: 1.1.0. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

GO właściciela z 2026-12-08 do obliczeń dla zawężonego zakresu. Na podstawie dostępnych części źródeł odróżniono cel modelu od celów najbliższych modeli kosztów; kompletność sprawdzenia literatury nadal ogranicza brak dostępu do pełnego tekstu Caputo i in.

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
| [Caputo, Pelagagge i Salini (2017)](https://www.sciencedirect.com/science/article/abs/pii/S0360835217301353), abstrakt i wprowadzenie dostępne u wydawcy, DOI `10.1016/j.cie.2017.04.004`; omówienie u Fagera, sekcja „Framework for analysing links between kit errors and kit preparation design” | Model kosztu błędów i poprawek w przygotowaniu i dostawie zestawu; najbliższy kontekst kosztowy. Dostęp do całości pracy Caputo niepotwierdzony; nie można na tej podstawie wykluczyć odpowiednika proponowanej reguły. |

## Ocena wkładu i wykonalności

Najmocniejszym wkładem jest granica **identyfikowalności** i wycena pomiaru uzupełniającego, nie nowy próg Bayesa. Już model deterministyczny daje kolizję: dla $L=S+M-D$, stany $(S,M,D)=(0,0,0)$ i $(0,1,1)$ mają $L=0$, choć tylko drugi oznacza pominiętą operację. Analogicznie $L=1$ oznacza zarówno pojedynczą zapasową część $(1,0,0)$, jak i pojedyncze pominięcie $(0,1,0)$. Jeżeli rozkłady obserwacji zależą wyłącznie od $L$, warunkowo niezależne powtórzenia tego samego pomiaru mogą poprawić ocenę wartości $L$, ale nie rozróżnią stanów o wspólnym $L$. Przy znanych priorach i rozkładach można klasyfikować ryzyko, lecz nie rozpoznać stanu pojedynczego montażu z samego bilansu.

Dla binarnej decyzji o zaakceptowaniu montażu, przy stracie $C_M$ za przeoczenie i $C_F$ za fałszywy alarm, najlepsze ryzyko bez dodatkowej obserwacji wynosi $r(p)=\min\{C_Mp,C_F(1-p)\}$, gdzie $p=P(M>0\mid L)$. Maksymalną ceną odczytu $Y$ przy danym $L$ jest różnica $r(p)-E[r(P(M>0\mid L,Y))\mid L]$. To granica dla określonych strat i modelu obserwacji, nie wynik empiryczny. Reguła z dodatkową informacją może się opłacić tylko wtedy, gdy jej cena mieści się poniżej tej granicy.

**Próba obalająca:** przy wspólnych scenariuszach i identycznych informacjach zestawić najlepszą skalibrowaną regułę korzystającą tylko z $L$, regułę z dodatkową informacją o wykonaniu operacji oraz zawsze/nigdy kontroluj. Porównać koszt łączny po naliczeniu ceny pomiaru, zmieniając częstość kolizji, zakłócenie priory i jakość sygnału. Wkład aplikacyjny słabnie, jeśli koszt zakupu informacji pochłania oszczędność w całej wcześniej uzasadnionej siatce. Porównanie z samym arbitralnym progiem nie wystarczy.

Wykonalność: mały model dyskretny wystarczy do dokładnej enumeracji w Pythonie, bez danych empirycznych i sprzętu. [Repozytorium autorów](https://ricerca.univaq.it/handle/11697/121611) oraz dostępne części wersji wydawcy potwierdzają analizę kosztów w łańcuchu dostarczania i poprawiania zestawów. Opisane w nich drzewo zdarzeń śledzi źródła i naprawę błędów; nasz model oblicza wartość informacji warunkowo przy wspólnym odczycie netto. Przed decyzją o zgłoszeniu sprawdzić, czy pełny tekst Caputo lub prace cytujące formalizują ten sam mechanizm kompensacji pominięć i strat. Nie używać częstości z badań kittingowych jako kalibracji bez odrębnego uzasadnienia.

## Porównanie pomiaru operacji (2026-12-08)

- Wyszukiwanie: `automatic bolt screw presence detection vision assembly workstation missing screw inspection system Sensors Machines article full text MDPI assembly` oraz `manual assembly error detection part presence Industrial assembly computer vision action sequence assembly verification industrial study open access original screw`. Przeczytano części wskazane poniżej w otwartych pełnych tekstach.
- [Chen i in. (2020)](https://doi.org/10.3390/s20154208), sekcje 3–4 i 6: rozpoznawanie czynności i segmentacja produktu w celu obserwacji montażu. W P01 samo pozyskanie tego rodzaju informacji jest decyzją po odczycie bilansu; nie powielamy algorytmu wizyjnego ani ocen jego skuteczności.
- [Silva i Paladini (2025)](https://doi.org/10.3390/machines13020098), sekcja 3, Tab. 2–3 i Rys. 9: wdrożony system wizyjny dla konkretnych usterek, między innymi brakującej śruby i otworu bez gwintu. Przykład uzasadnia sens odrębnej obserwacji, ale nie jej dokładność w modelu P01.
- Najbliższe prace o kosztach kittingu i obserwacji operacji pełnią różne role. P01 bada decyzję po wspólnym odczycie netto. Nadal nie uzyskano pełnego tekstu Caputo i in. z 2017 r.; obecne rozróżnienie opiera się na jawnie oznaczonych źródłach, bez twierdzenia o pierwszeństwie.

## Uzupełnienie audytu dla v1.2.0 (2026-12-08)

- Di Francesco, Chryssanthopoulos, Faber i Bharadwaj (2021), [pełny tekst HTML](https://doi.org/10.1017/dce.2021.18), sekcja 2.2, równania 4–5 i rys. 1: wspólna optymalizacja inspekcji i decyzji terminalnej oraz wartość informacji; sekcja 3: modelowanie niedoskonałej informacji; sekcja 4: przykład korozji. Stanowi precedens metodologiczny, a nie kalibrację modelu montażowego. Wkład P01 ograniczono do analizy odwrócenia porównań kosztowych dla bilansu części i ustalonego niedopasowania prioru; dekompozycja jest tożsamością diagnostyczną, nie nowym twierdzeniem.
- Powtórne sprawdzenie DOI Caputo: [L'Aquila](https://ricerca.univaq.it/handle/11697/121611) udostępnia abstrakt, a [Roma Tre](https://iris.uniroma3.it/handle/11590/318222) opis bibliograficzny; oba wskazują brak załączonego pełnego tekstu. Wydawca udostępnia indeksowane fragmenty. Status: PARTIAL; brak podstaw do rozstrzygnięcia pierwszeństwa. Odbiór porównania na poziomie reguły akwizycji pozostaje otwarty. W tekście jawnie opisano zakres dostępnych dowodów.

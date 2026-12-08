# T01: Problem zaginionej skarpetki

Data: 2026-12-08. Wersja audytu: 1.0.0. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

NO-GO w obecnej postaci. Zachować HOLD i zawęzić pytanie przed powrotem do T01.

To rekomendacja audytu, a nie akceptacja właściciela. Status projektu pozostaje `IDEA_HOLD`. Nie uruchomiono eksperymentu.

## Wyszukiwanie i zakres dowodów

Etap rozpoznawczy, publiczny indeks WWW, 2026-12-08. Otwierano teksty wydawców i kopie autorskie; poziom dostępu oznaczono przy odnośnikach. Włączano źródła pierwotne pokrywające mechanizm, koszt albo najsilniejszy komparator. Wyłączano duplikaty i teksty wspólne wyłącznie tematycznie. Nie jest to przegląd systematyczny ani dowód braku wcześniejszych prac.

Zapytania:

- `Edmonds paths trees flowers matching 1965 full text minimum weight unmatched rejection non bipartite graph matching`
- `Fellegi Sunter theory record linkage clerical review 1969 full text reject option matching assignment`
- `Sadinle Bayesian Estimation of Bipartite Matchings for Record Linkage arxiv 1601 partial Bayes estimate`
- `non-bipartite record linkage general graph pair matching abstention weighted matching unordered matching uncertainty duplicate graph matching`

## Macierz źródeł

| Źródło i lokalizator | Znaczenie dla zakresu i granice przeniesienia |
| --- | --- |
| [Edmonds (1965)](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Edmonds1965.pdf), s. 449 i 459 | Dopasowanie maksymalnej liczności w grafie ogólnym; algorytm i sama niedwudzielność nie są wkładem. |
| [Fellegi i Sunter (1969)](https://nhis.ipums.org/nhis/resources/Fellegi69.pdf), opis reguły decyzji w tekście | Klasyczny podział decyzji o powiązaniu na powiązanie, brak powiązania i przypadek nierozstrzygnięty. |
| [Sadinle (2017)](https://www2.stat.duke.edu/~rcs46/linkage_readings/2016-Sadinle-BipartiteMatching.pdf#page=16), sekcja 5; [DOI](https://doi.org/10.1080/01621459.2016.1148612) | Częściowy estymator przy niepewności i różnych stratach. Najbliższy komparator decyzyjny, lecz ustawienie jest dwudzielne. |

## Ocena wkładu i wykonalności

Przy stałej karze $u$ za obiekt bez pary, cel $\sum_{e\in M}c_e+u(n-2|M|)$ jest dokładnie równoważny maksymalizacji $\sum_{e\in M}(2u-c_e)$ na tym samym grafie. Dla kar wierzchołkowych wagą krawędzi staje się $u_i+u_j-c_{ij}$. To redukcja do istniejącego zadania, także przy nieparzystej liczbie elementów. Sadinle uzasadnia osobne oznaczenie decyzji niepewnej; w tym projekcie brak prawdziwego partnera oraz wstrzymanie decyzji muszą mieć odrębne znaczenie.

**Warunek zmiany decyzji:** uzasadnić rzeczywisty typ symetrycznej partii, w której brak partycji jest istotny, oraz mechanizm błędnej kalibracji przy brakach zależnych od cech. Wtedy mierzyć wpływ kalibracji na koszt według ukrytej prawdy, porównując go z ważonym dopasowaniem o tych samych wejściach i deterministycznym rozwiązywaniu remisów. Jeśli luka znika na tym komparatorze, wybrać demonstrację dydaktyczną zamiast artykułu algorytmicznego.

Wykonalność: enumeracja małych grafów i kontrola równoważności są proste. W ocenie praktycznej minimalizacja celu obserwowalnego nie gwarantuje spadku rzeczywistego kosztu; oracle ma służyć wyłącznie do dolnego ograniczenia.

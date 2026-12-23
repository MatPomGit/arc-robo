# T01: Nauka o produktywnym bałaganie

Data: 2026-12-08. Wersja audytu: 1.0.0. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

NO-GO w obecnej postaci. Sama opłacalność selektywnego porządkowania jest już badana w okresowym rozmieszczaniu zapasów.

To rekomendacja audytu, a nie akceptacja właściciela. Status projektu pozostaje `IDEA_HOLD`. Nie uruchomiono eksperymentu.

## Wyszukiwanie i zakres dowodów

Etap rozpoznawczy, publiczny indeks WWW, 2026-12-08. Otwierano teksty wydawców i kopie autorskie; poziom dostępu oznaczono przy odnośnikach. Włączano źródła pierwotne pokrywające mechanizm, koszt albo najsilniejszy komparator. Wyłączano duplikaty i teksty wspólne wyłącznie tematycznie. Nie jest to przegląd systematyczny ani dowód braku wcześniejszych prac.

Zapytania:

- `optimal storage assignment turnover based Hausman Schwarz Graves 1976 full text warehouse search sorting cost self organizing list Sleator Tarjan amortized`
- `optimal workstation organization sorting costs retrieval storage assignment assembly point of use full text`
- `warehouse rewarehousing dynamic storage assignment relocation cost periodic re-slotting Kofler full text optimization`

## Macierz źródeł

| Źródło i lokalizator | Znaczenie dla zakresu i granice przeniesienia |
| --- | --- |
| [Hausman, Schwarz i Graves (1976)](https://doi.org/10.1287/mnsc.22.6.629), abstrakt wydawcy | Odniesienie dla statycznych polityk opartych o rotację; nie stanowi dowodu dla stanowisk montażowych ani kosztów szukania wzrokowego. |
| [Kofler i in. (2010)](https://www.msc-les.org/proceedings/emss/2010/EMSS2010_77.pdf), opis modelu i heurystyk reorganizacji | Najbliższy komparator: ponowne przypisywanie lokalizacji według wzorców pobrań i symulacyjna ocena reorganizacji. |
| [Kofler (2014)](https://www.researchgate.net/publication/280157450_Optimising_the_storage_location_assignment_problem_under_dynamic_conditions), pełny tekst autora, sekcje 4.4–4.6 | Wielookresowe rozmieszczanie i wybór między pełną a wybiórczą relokacją; bezpośredni precedens dla badanego kompromisu. |
| [Rivest (1976)](https://people.csail.mit.edu/rivest/pubs/Riv76a.pdf), model wyszukiwania sekwencyjnego | Odniesienie dla adaptacji porządku do pobrań. Koszty przeszukiwania listy nie są tożsame z czasem pracy operatora. |

## Ocena wkładu i wykonalności

Jeśli całkowity czas ma składać się tylko z dostępu do lokalizacji i kosztu zmiany przypisania, otrzymujemy wariant wielookresowego problemu rozmieszczania. Sama skala stanowiska nie daje nowego mechanizmu.

**Warunek zmiany decyzji:** uzasadnić obserwowalną cechę stanowiska niewystępującą w obecnym modelu, np. mylenie podobnych, sąsiadujących części przy zachowaniu tego samego czasu dojścia. Porównać politykę uwzględniającą tę cechę z mocnym selektywnym rozmieszczaniem, a nie tylko z porządkiem statycznym i pełną reorganizacją. Kontrola ujemna wyłącza efekt sąsiedztwa. Gdy koszt pomyłek pozostaje nieznany, rozpatrywać zakresy modelowe zamiast wniosków ergonomicznych.

Wykonalność: symulacja małych układów jest prosta, ale publikowalny wkład wymaga uprzedniego operacjonalizowania mechanizmu i poszukania jego odpowiednika w badaniach nad kittingiem i prezentacją podobnych części.


## Uzupełnienie T01 (2026-12-23): jakość i niepewność decyzji

Dodatkowe zapytania: `order picking similar items adjacent storage location picking errors experiment visual similarity warehouse picking mispick research full text`, `storage assignment similar looking products picking errors optimization mispick storage location assignment confusion risk`, `warehouse storage location allocation look alike items picking error separation optimization visual similarity`.

- Kofler i in. (2010), [pełny tekst](https://www.msc-les.org/proceedings/emss/2010/EMSS2010_77.pdf), sekcje 1–2, równania 8–10: dostępność i powinowactwo komponentów; nie zastępuje walidacji kosztu błędów. Współbieżność zamówień to nie podobieństwo wizualne.
- Fager i in. (2021), [pełny tekst](https://research.chalmers.se/publication/521355/file/521355_Fulltext.pdf), wyniki Case A/B, analiza „Storage policy” i tabela 5: trzy przypadki motoryzacyjne, rozdzielanie wizualnie podobnych części oraz ograniczenie przez kolejność montażu. Dane jakościowe nie wyznaczają modelowej wartości przyrostu prawdopodobieństwa pomyłki.
- Diefenbach i Glock, [abstrakt konferencyjny](https://publications.waset.org/abstracts/142787/storage-assignment-strategies-to-reduce-manual-picking-errors-with-an-emphasis-on-an-ageing-workforce), akapity o modelowaniu środków zapobiegania błędom i porównaniu obliczeniowym. Bez pełnego tekstu nie potwierdzono obsługi niepewności. Sam składnik ryzyka sąsiedztwa nie spełnia warunku nowości.

**REVISE / HOLD, nie GO.** W wersji 0.3.0 manuskryptu zaproponowano porównanie odporności decyzji relokacji na niepewne ryzyko i korektę, z mocnym komparatorem uwzględniającym błędy punktowo. Przed T02 konieczny dokładniejszy audyt optymalizacji odpornej i dynamicznej z kosztami jakości, wybór zakresu i decyzja właściciela. Wykonano wyłącznie rozumowanie projektowe, bez realizacji T02–T09. Granice przedziałowe nie są przedziałami ufności i nie stanowią estymat ryzyka człowieka.

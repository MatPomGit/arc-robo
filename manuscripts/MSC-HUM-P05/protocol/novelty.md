# T01: Paradoks leniwego robota

Data: 2026-12-08. Wersja audytu: 1.0.0. Rewizja bazowa: `437003dfc09ae9e81cdb2f12c3fd1d40c6686da9`. Właściciel naukowy: Mateusz Pomianek.

## Decyzja robocza

NO-GO w obecnej postaci. Celowe oczekiwanie dla grupowania zleceń ma silne precedensy.

To rekomendacja audytu, a nie akceptacja właściciela. Status projektu pozostaje `IDEA_HOLD`. Nie uruchomiono eksperymentu.

## Wyszukiwanie i zakres dowodów

Etap rozpoznawczy, publiczny indeks WWW, 2026-12-08. Otwierano teksty wydawców i kopie autorskie; poziom dostępu oznaczono przy odnośnikach. Włączano źródła pierwotne pokrywające mechanizm, koszt albo najsilniejszy komparator. Wyłączano duplikaty i teksty wspólne wyłącznie tematycznie. Nie jest to przegląd systematyczny ani dowód braku wcześniejszych prac.

Zapytania:

- `dynamic batching wait setup holding cost online batch scheduling N policy Yadin Naor queueing optimal removal service station full text`
- `Deb Shanthikumar bulk service queues optimal control 1973 waiting batching queue setup cost full text`
- `Online scheduling family setup times maximum flow time deliberate idle patient setup family online scheduling arxiv`

## Macierz źródeł

| Źródło i lokalizator | Znaczenie dla zakresu i granice przeniesienia |
| --- | --- |
| [Deb i Serfozo (1973)](https://doi.org/10.2307/1426040), abstrakt wydawcy i opis twierdzenia progowego | Reguła czekania do liczności progowej jest optymalna w określonym modelu kolejek z obsługą partiami. Przypadek bezpośrednio wyklucza nowość ogólnej idei oczekiwania. |
| [Deb i Serfozo (1976)](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/optimal-control-of-batch-service-queues-with-switching-costs/A0C495FBD2E5E9E93DB0A64CCA4ED193), opis modelu wydawcy | Dwa progi wynikające z kosztów włączania i wyłączania obsługi. Nie utożsamiać tego kosztu z macierzą przezbrojeń między typami zleceń. |
| [Makiš (1985)](https://www.kybernetika.cz/content/1985/3/197/paper.pdf), s. 197 i model kosztu | Jawny precedens porównania kosztów oczekiwania pod różnymi regułami progowymi i ostrożne uzasadnienie silniejszej linii bazowej. |
| [Mäcker i in.](https://arxiv.org/pdf/1709.05896), wprowadzenie i definicja modelu | Harmonogramowanie online z czasem przezbrojenia i kryterium maksymalnego czasu przepływu. Najbliższy komparator dla limitów opóźnień; wyniku nie można bezpośrednio przenieść na asymetryczną macierz przezbrojeń i cel kosztowy. |

## Ocena wkładu i wykonalności

Porównanie wyboru „czekaj albo obsługuj” z natychmiastowym rozpoczęciem oraz jednym stałym batchingiem nie odróżnia projektu od rozpoznanej teorii kolejek i może zawyżyć wartość adaptacji. Warunkiem powrotu jest porównanie z podejściem Mäcker i in. oraz znalezienie komparatora z asymetrycznymi przezbrojeniami zależnymi od kolejności i tym samym ograniczeniem opóźnień; sam próg oczekiwania nie wystarcza.

**Próba obalająca po zmianie zakresu:** sprawdzić, czy polityka reagująca na asymetrię przezbrojeń i wiek najstarszego zlecenia obniża koszt względem dostrojonej wieloprogowej polityki z limitem wieku przy tym samym odsetku przekroczeń. Rozliczać cały skończony napływ po opróżnieniu kolejki, bez porównywania różnych zbiorów ukończonych zleceń. Kontrola: przy zerowym koszcie i czasie przezbrojenia czekanie wyłącznie po to, aby amortyzować przezbrojenie, traci uzasadnienie. Próg z wykorzystaniem przyszłych zleceń jest benchmarkiem offline, nie konkurentem online.

Wykonalność: symulator zdarzeniowy jest prosty; największym kosztem jest uzasadnienie modelu terminów i porównania z literaturą harmonogramowania, a nie generowanie zdarzeń.

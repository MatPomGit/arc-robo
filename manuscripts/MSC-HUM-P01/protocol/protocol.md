# MSC-HUM-P01. Protokół obliczeniowy v1.0.0

Data: 2026-12-08. Właściciel naukowy: Mateusz Pomianek. Zakres zaakceptowany: diagnostyka nierozróżnialności bilansu części i wartość dodatkowej informacji. Badanie modelowe, bez ludzi, urządzeń i kalibracji przemysłowej.

## Model i obserwacje

$S,M,D$ to wskaźniki obecności jednej zapasowej części, pojedynczej pominiętej operacji i straty jednej części. Są niezależnymi zmiennymi Bernoulliego. $L=S+M-D$ to bilans liczony względem liczby części, które powinny zostać użyte. $L=-1$ oznacza niedobór w bilansie; nie jest ujemną fizyczną liczbą śrub. $M$ to stan błędu będący celem kontroli, a $D$ jest źródłem niejednoznaczności. Model nie traktuje każdej straty części jako pominiętej operacji.

Po zapłaceniu ceny odczytu dostępny jest sygnał $Y$ o takim samym prawdopodobieństwie poprawnej klasyfikacji przy $M=0$ i $M=1$. Warunkowo względem $M$ sygnał nie zależy od $S,D$. To idealizacja informacji o operacji, nie charakterystyka czujnika. Pozostałe polityki nie mogą zobaczyć sygnału bez uwzględnienia jego kosztu. Wspólne stany ukryte służą wyłącznie do punktacji. Decyzja `alarm` rozpoznaje pominięcie; model wycenia fałszywy alarm i przeoczenie, ale nie modeluje czynności naprawczej.

## Komparatory i estymand

1. **Bilans:** po $L$ wybiera akcję o mniejszym oczekiwanym koszcie.
2. **Stały odczyt:** kupuje $Y$ zawsze i minimalizuje koszt warunkowo względem $(L,Y)$.
3. **Selektywny odczyt:** kupuje $Y$, jeśli oczekiwana redukcja ryzyka po $L$ ściśle przekracza cenę sygnału; potem działa jak komparator 2.
4. **Reguła licznikowa:** zgłasza alarm przy $L\ne0$, bez odczytu. Ma rolę opisową, a nie najmocniejszego komparatora.
5. **Brak alarmu:** nigdy nie zgłasza alarmu ani nie kupuje sygnału.

Podstawowy kontrast: koszt samego bilansu minus oczekiwany łączny koszt selektywnego odczytu dla każdego scenariusza. Równolegle raportujemy kontrast ze stałym odczytem i gorsze scenariusze przy niedopasowaniu. Koszt fałszywego alarmu wynosi 1 jednostkę; koszt przeoczenia i cena odczytu zmieniają się zgodnie z konfiguracją. Raport obejmuje odsetek przeoczonych pominięć wśród $M=1$, odsetek fałszywych alarmów wśród $M=0$ oraz częstość odczytu. Przy remisie nie kupujemy sygnału ani nie zgłaszamy alarmu. Stały prior ma pełny nośnik dla stanów S, M i D. Przy dopasowaniu zdarzenia o masie zero nie wpływają na wynik.

## Zamrożenie siatki i weryfikacja

Konfiguracja `frozen.json` została zapisana przed główną enumeracją. Dla każdej komórki porównujemy te same 16 możliwych stanów $(S,M,D,Y)$ z ich dokładnymi prawdopodobieństwami, także gdy część stanów ma masę zero. Przy dopasowaniu priory są parametrami świata, a przy niedopasowaniu przyjmują stałe wartości z konfiguracji. Nie stroimy reguł według wyników siatki. Przypadki pilotażowe to odrębne przypadki analityczne, nie powtórzenia z siatki. Nie ma losowania, błędu Monte Carlo, przedziału MC ani podstaw do traktowania komórek jak losowej próby z fabryk. Krok pilotażu w roadmapie pełni rolę kontroli analitycznej zamiast estymacji wymaganej liczby replikacji.

Warunki kontrolne: losowy sygnał ma zerową wartość przy modelu dopasowanym; doskonały sygnał przy zerowej cenie usuwa błędy decyzyjne; przy dodatniej cenie doskonałego sygnału korzyść z odczytu ma zamknięty wzór. Dodatkowo enumerujemy wszystkie dopuszczalne drzewa decyzji oddzielnie dla każdej wartości $L$, aby zweryfikować politykę w małym modelu dopasowanym. Zestawienia zakresów opisują wyłącznie zaprojektowaną siatkę. Dane symulacyjne nie są pomiarami.

# MSC-ZAH-P05 — Naturalność ruchu mechanicznego robota a niesamowitość

Wersja opisu 0.2.0, 2026-12-23. Właściciel naukowy: Mateusz Pomianek (MatPomGit). Program ARC Robo, status IDEA_HOLD.

## Pytanie badawcze

Czy kontrast wysokiej i niskiej naturalności ruchu dla niesamowitości przenosi się pomiędzy nagraniem mechanicznego robota a dopasowanym renderingiem? Czy gotowość do interakcji może wzrastać mimo większej niesamowitości?

## Kandydacki projekt

W pierwszej kolejności kwalifikacja praw i istniejących bodźców: dwie mechaniczne formy, po sześć niezależnych sekwencji, trzy warianty ruchu (niski, pośredni, wysoki) i dwa pochodzenia bodźca (rzeczywiste nagranie, dopasowany rendering). 72 klipy, 12 wyświetleń na obserwatora, sześć zrównoważonych list; każdy obserwator widzi jedną wersję danej sekwencji. Brak wymogu uruchomienia robota. Po wymaganych zgodach niezależny pilotaż kalibracji, następnie ewentualne badanie dorosłych. Kandydacka liczebność 36–84 w wielokrotnościach 6; przed rekrutacją ustalić liczebność na podstawie wariancji i docelowej precyzji.

## Wyniki i analiza

Główny: różnica między kontrastami wysoki–niski poziom naturalności w dwóch pochodzeniach bodźca, dla czteropozycyjnej podskali eerie zrewidowanego indeksu Ho i MacDormana. Skala -3..3, wyższy wynik oznacza większą niesamowitość. Kandydacka granica praktycznej równoważności ±0,5 punktu do zatwierdzenia. Oddzielny wynik dodatkowy: gotowość do interakcji (pojedyncza ocena), pośredni poziom jako kontrast nieliniowości. Model skrzyżowany obserwator × sekwencja; raportować przedziały 95% oraz 90% dla równoważności, brakujące obserwacje i analizy wrażliwości. Pełne definicje w [main.tex](main.tex); [audyt literatury i wykonalności](protocol/novelty.md).

## Ograniczenia i bramki

ST-08: DIRECT_PLAN, NOT_VERIFIED. Nie ustalono legalnego pełnego zestawu bodźców, aparatury ani zatwierdzonego protokołu. Bez sparowanych nagrań render-only pozostaje kwalifikacją techniczną, nie badaniem transferu. Nie wnioskować o fizycznej współobecności, rzeczywistym zachowaniu uczestnika, sprawności i bezpieczeństwie robota. Brak EEG i okulografii. Nie ma wyników. T01 wymaga decyzji właściciela.

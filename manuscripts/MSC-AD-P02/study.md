# Prospektywny plan badania: MSC-AD-P02

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; protokół niezamrożony, brak wyników.

## Pytanie badawcze

Czy robot korzystający z jawnej eskalacji i potwierdzania poleceń ogranicza niebezpieczne interwencje przy zachowaniu samodzielności użytkownika?

## Hipoteza robocza H1

Polityka pomocy z potwierdzeniem i eskalacją zmniejsza częstość niewłaściwych interwencji względem stałego harmonogramu przy porównywalnym zakresie pomocy.

## Projekt i populacja

Symulowane, bezpieczne scenariusze czynności domowych; porównać przypomnienia stałe, kontekstowe i kontekstowe z potwierdzaniem. Najpierw model i scenariusze, bez fizycznego wdrożenia.

Symulacja bez uczestników.

Jednostka analizy: Niezależna replikacja scenariusza; zdarzenia zagnieżdżone. Liczebności jeszcze nie ustalono.

## Wskaźnik główny

Niewłaściwe interwencje na zaplanowaną okazję (proporcja). Liczba interwencji sprzecznych z uprzednio ustaloną rubryką potrzeb i bezpieczeństwa podzielona przez liczbę okazji.

## Wskaźniki dodatkowe

Skuteczne wsparcie, niepotrzebne przerwania i eskalacje do opiekuna.

## Analiza i ograniczenia

Sparowane symulacje na tych samych scenariuszach; analiza wrażliwości na błędy detekcji i preferencje pomocy. Odrębnie ocenić ryzyko niepodjęcia działania.

Jest to symulacyjna koncepcja polityki HRI, nie zweryfikowany robot opiekuńczy. Nie wolno automatyzować działań medycznych. MSC-AAL-P06 dotyczy alertów opiekunów, a MSC-AD-P01 pamięci użytkownika.

Protokół i etyka: Niepotwierdzone; plan nie upoważnia do rekrutacji, pomiarów ani publikacji. Plan maszynowy: [study.yaml](study.yaml).

## Dedykowana analiza wrażliwości (E1.19)

Kalibracja GLMM E1.18 dotyczy innych punktów końcowych. W dedykowanej symulacji należy generować sparowane trajektorie trzech polityk w tych samych scenariuszach, różnicując częstość potrzeby pomocy, błędne rozpoznanie intencji, brak potwierdzenia i korelację okazji wewnątrz scenariusza. Bootstrap całych scenariuszy musi zachowywać wszystkie trzy polityki; obok ryzyka niewłaściwej interwencji raportować pominiętą pomoc i zakres pomocy. Liczba niezależnych scenariuszy wymaga własnej kalibracji.

## Uściślenie projektowe (do T02)

Zaproponowano model dwuetapowy: detekcja D oraz potwierdzenie Q, warunkowo względem Y, czyli dopuszczalnej potrzeby. Pokrycie sa; przy identycznym pokryciu przewaga względem losowo ograniczonej polityki kontekstowej ma znak a−b. W [manuskrypcie](main.tex) opisano 12 okazji na scenariusz, parametry konstrukcyjne, niezależne strojenie/test, tolerancję dopasowania do zatwierdzenia i bootstrap całych scenariuszy. Odrębnie są mierzone pytania, odmowa i nierozstrzygnięta eskalacja. Brak pomiarów lub eksperymentu; T01 [audyt](protocol/novelty.md) czeka na decyzję GO.

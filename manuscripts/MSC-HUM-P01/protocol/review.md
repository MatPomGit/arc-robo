# Odbiór MSC-HUM-P01 v1.1.0

Data: 2026-12-08. Weryfikacja wykonawcza, bez niezależnej akceptacji naukowej.

| Teza | Dowód i granice |
| --- | --- |
| Wspólny bilans jest możliwy przy różnym stanie montażu | Dwie pary stanów w sekcji 2 manuskryptu; bilans sprawdzony w testach. |
| Selektywna reguła przy dopasowaniu nie jest droższa niż obie reguły stałe | Porównanie ryzyka warunkowego oraz odrębna enumeracja drzew dla małego przykładu. Manifest: 0 pogorszeń dla obu komparatorów. |
| Przewaga może się odwrócić przy stałym priorze | Manifest: 116/972 pogorszeń względem samego bilansu, 30/972 względem stałego odczytu; zakres dotyczy zamrożonej siatki, nie rozkładu przemysłowego. |
| Wzorce dla 116 i 30 przypadków pogorszenia | `results/diagnostics-v1.1.0.json`, mapa 12 przekrojów po 81 konfiguracji. Przekroje wtórne, bez zmiany ustalonej siatki. |
| Rozkład nadwyżki kosztu | Teoria i przykłady w sekcjach 3–4, dokładna tożsamość w każdej z 972 komórek po porównaniu z polityką skalibrowaną; to nie dekompozycja przyczynowa. |
| Wyniki można odtworzyć | Konfiguracja, skrypty i CSV rozpakowywany z archiwum; manifest zawiera ich skróty. |

Do niezależnego odbioru: odtworzyć wyniki z zapisanej rewizji, sprawdzić założenie o użyteczności sygnału i pełny tekst Caputo i in. dla sprecyzowania wkładu, następnie zdecydować o gotowości do konwersji do formatu TiAM. Publikacja i zgłoszenie pozostają poza tym etapem.

## Poprawki po recenzji v1.1.0

Rewizja odniesienia: `0252858f17bf8b070bed1bb00a8e3d7bf3fc16f1`. Wersja źródła po zmianach: 1.2.0. Zakres zmian: B01 częściowo (zawężenie roszczenia, pełny tekst nadal PARTIAL), M01–M05 (wkład, siatka, literatura, komparator dekompozycji, miary dodatkowe), M06 (instrukcja i zawartość pakietu, jego udostępnienie po odbiorze i anonimizacji), poprawki abstraktu, granic wykresu i bezpiecznego --out. Największe nadwyżki pozostają w przykładach liczbowych. Protokół, siatka i wyniki pierwotne zachowane.

Weryfikacja wykonawcza: odtworzony lokalnie CSV ma SHA-256 `083bc0e1951679b811d6dfade46b9272cab8b643c98e3b773bffd7b00e9bcf3c`, zgodny z manifestem; 1944 wiersze. Podsumowanie miar dodatkowych wyliczono z tego CSV. Aktualny PDF v1.2.0 oraz niezależny odbiór zmian: NOT_RUN. Pełny tekst Caputo: PARTIAL. Status zgłoszenia: HOLD do ponownego odbioru naukowego i formatu TiAM.

## Weryfikacja E4.0

Niezależna enumeracja stanów i minimalizacja ryzyka dla całej siatki potwierdziły wszystkie 40 zaokrąglonych wartości tabeli miar dodatkowych oraz główne kontrasty (367/605/0, 729/243/0, 360/496/116, 690/252/30). Dodano automatyczne porównanie tabeli z odtwarzanym CSV oraz porównanie całych plików manifestu, diagnostyki i CSV w CI. Eksport PDF z istniejącego kompilatora CI nie publikuje artykułu. Akceptacja wizualna, pełny tekst Caputo i odbiór naukowy pozostają odrębnymi bramkami.

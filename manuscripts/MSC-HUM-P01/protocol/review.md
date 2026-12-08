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

## Odbiór techniczny PDF v1.2.0 (2026-12-08)

- Rewizja kompilacji i reprodukcji: `570c6b8bc11f01e116950f0369b6ebb61d51f817`; [CI #135](https://github.com/MatPomGit/arc-robo/actions/runs/48003471380): wszystkie trzy zadania PASS. Python 3.12.16; 54 testy repozytorium i 5 testów modelu PASS. Porównanie manifestu, diagnostyki i nieskompresowanego CSV bajt w bajt: PASS; kontrola 40 wartości tabeli 3: PASS.
- [Artefakt PDF](https://github.com/MatPomGit/arc-robo/actions/runs/48003471380/artifacts/16142830940), 270544 bajty po rozpakowaniu, SHA-256 `ac2ba5eb0f57e5a213ec0dad2d881185af6f417fc1545c140f031918773c9f4b`. Retencja artefaktu: do 15.12.2026. Plik został pobrany i wyrenderowany w 130 DPI; kontrola układu wszystkich ośmiu stron A4, szczegółowo obu rysunków i trzech tabel: PASS. Widoczny tytuł, autor, wersja 1.2.0 oraz zgodne liczby w tabelach. Brak zauważonych obcięć i nakładania się elementów. PDF nie został dodany jako trwały binarny plik Git w tym kroku.
- T08 PASS (technicznie), T09 HOLD (pełny tekst Caputo nadal PARTIAL; niezależna akceptacja naukowa wersji 1.2.0 oczekuje). Szablon TiAM, anonimizacja pakietu i zgłoszenie NOT_RUN. Zmiany dowodowe po tym przebiegu nie modyfikują źródła LaTeX ani wyników.

## Zamknięcie B01 i kontrola zmian v1.2.1 (2026-12-08)

Pełny tekst Caputo i in. (2017), DOI 10.1016/j.cie.2017.04.004, został dostarczony i przeanalizowany. B01: PASS względem tego źródła; szczegółowe lokalizatory znajdują się w [audycie nowości](novelty.md). W sekcji 1.1 manuskryptu zastąpiono porównanie oparte na abstrakcie porównaniem metod i zakresów, z rozróżnieniem nadmiarowego typu części i nadmiernej liczebności wymaganego typu. Wkład pozostaje ograniczony do modelowej analizy decyzji przy niedopasowaniu prioru. Nie stwierdzono konieczności rozszerzania badania. Zamrożony protokół, skrypty analityczne i wyniki pozostają bez zmian. Rewizja bazowa zmian: `8e9703424e5ed3f3b1762e686cc00d1155ed18b2`. Ponowny odbiór techniczny PDF v1.2.1 i odrębna recenzja finalnego manuskryptu oczekują; autor poprawek nie nadaje sobie niezależnej akceptacji. Zgłoszenie i format TiAM: NOT_RUN.

## E5.0: odbiór wykonawczy v1.2.1 (2026-12-08)

Rewizja źródłowa i kompilacyjna: `06d697bcd1d1193979289ba0f1b2ccf401e92fe0`. [CI #137](https://github.com/MatPomGit/arc-robo/actions/runs/48043315278): trzy zadania PASS, 54 testy repozytorium i 5 testów modelu PASS; Python 3.12.16; reprodukcja 1944 wierszy i kontrola 40 wartości tabeli PASS. Porównania manifestu, diagnostyki oraz CSV wykonano w CI bez zmian danych wejściowych. [PDF](https://github.com/MatPomGit/arc-robo/actions/runs/48043315278/artifacts/16159801815): 8 stron A4, 271170 bajtów, SHA-256 `e946cceaaa89edb71d84173217353e7effbed8a42371b2c2d5300905911423cd`, retencja do 15.12.2026. Pobrano PDF, wyrenderowano wszystkie strony w 105 DPI i sprawdzono ryciny, tabele, wersję, porównanie Caputo oraz odsyłacze. Brak zauważonych obcięć; MINOR: na początku s. 3 pozostaje pojedyncze słowo „is” przed równaniem, odstępy podpisów tabel są niewielkie. Poprawić przy konwersji wydawniczej.

Odbiór wykonawczy: PASS. B01 względem Caputo: PASS; M01–M05 wdrożone, M06 pozostaje do domknięcia przez udostępnienie anonimowego pakietu. Porównanie z Caputo zachowuje rozróżnienie między nadmiarowym typem części a nadmierną liczebnością wymaganego typu. Nie stwierdzono potrzeby nowych obliczeń z tego powodu. Niezależny odbiór T09: HOLD, ponieważ agent uczestniczący w redakcji nie zastępuje niezależnego recenzenta. Rekomendacja wykonawcza: przekazać przypiętą rewizję do odrębnej recenzji naukowej i rozważyć GO do konwersji; zgłoszenie NOT_RUN. PDF zachowany w artefakcie CI, trwały zapis w Git pozostaje otwarty. Ten commit dokumentacyjny nie modyfikuje manuskryptu ani wyników.

## Redakcja rysunków v1.2.2

Na życzenie właściciela przebudowano ryciny 1 i 2 bez zmiany modelu ani obliczeń. Rysunek 1 zawiera trzy obszary decyzyjne dla c=0.1 oraz otwarte markery remisów; rysunek 2 stosuje wspólną skalę szarości, dokładne wartości i sumy 116/30. Skrypt generuje wektorową mapę LaTeX z diagnostyki i umożliwia kontrolę --check. Ponowny odbiór PDF i niezależna ocena pozostają wymagane. Rewizja bazowa: `ef886834b29f7eda19e85ea859c8acc0745ff7e4`.

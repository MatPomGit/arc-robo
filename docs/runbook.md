# Runbook ARC Robo

## Przygotowanie
Sprawdź `git rev-parse HEAD`, `git status --short`, [instrukcje projektowe](../AGENTS.md), uprawnienia i aktywne obliczenia. Pracuj w izolacji; nie pobieraj prywatnych submodułów bez zgody.

## Walidacja i odtwarzanie
Zależności i wersje narzędzi zgodnie z [CI](../.github/workflows/validate-manuscripts.yml).

```bash
python3 scripts/build_manuscripts_index.py --check
python3 scripts/validate_arc_standard.py --strict --report
python3 scripts/validate_documentation.py
python3 scripts/validate_repository.py --phase scaffold
python3 scripts/update_programme_state.py --check
python3 -m unittest discover -s tests -v
python3 -B scripts/migration_preflight.py
```

Testy jednostkowe sprawdzają strukturę w trybie ścisłym, bez wyjątków historycznych. Dowody transferów są sprawdzane niezależnie od aktualnej treści manuskryptów. CI kontroluje aktualność indeksu manuskryptów i spójność wygenerowanego katalogu i buduje stronę w trybie ścisłym bez publikowania.

Kontroluj przypięte gitlinki `manuscripts/` i `software/`. Po zmianie gitlinku zaktualizuj w tym samym commicie odpowiadające mu SHA w rejestrach i zweryfikowane metadane źródłowe. Zachowaj historyczne pokwitowania transferów i manifesty eksperymentów. Wygeneruj `PROJECT_STATE.yaml` przez `python3 scripts/update_programme_state.py` oraz indeks przez `python3 scripts/build_manuscripts_index.py` po dodaniu gitlinków do indeksu Git. Przed wypchnięciem commitu uruchom walidację kontraktu na jego HEAD. Dla HRI i RVI po zweryfikowanym scaleniu w repozytorium źródłowym przypnij zatwierdzony SHA i dodaj odpowiedni gitlink do indeksu. Uruchom `python scripts/sync_submodules.py --project msc-hri-safety` albo `python scripts/sync_submodules.py --project msc-rvi` (można powtórzyć opcję dla obu). Skrypt zachowuje opis dowodu tylko przy identycznym pliku źródłowym; zmieniony lub niedostępny opis oznacza jako niepotwierdzony (`null`) do ponownego odbioru. Prywatne dane pozostają poza rejestrami. Nie aktualizuj nieobjętych zakresem gitlinków w tym samym przebiegu. Walidację v3 wykonaj w izolowanym środowisku z `config/schema-requirements.txt`. Kompiluj lokalne plany LaTeX zgodnie z CI (`python3 -B scripts/compile_manuscripts.py --pdf-dir build/ci-manuscripts`, katalog docelowy musi być nowy). CI odtwarza zamrożone wyniki MSC-HUM-P01, porównuje tabelę z CSV i zachowuje PDF tego artykułu przez 7 dni jako artefakt, bez publikacji. Następnie sprawdź wygenerowany `build/site/`, nie publikuj bez odrębnej zgody. Test symulacyjny nie jest potwierdzeniem działania fizycznego robota.

## Eksport lokalnych PDF (Windows)

Windows: uruchom `build-pdfs.bat` dwuklikiem lub w terminalu. Wymaga Pythona 3.11+, `latexmk` i `pdfinfo` (Poppler) w PATH. Brak `pdfinfo` przerywa przed kompilacją; tylko poprawny PDF z co najmniej jedną czytelną stroną może zastąpić istniejący plik. Brak `main.tex` zgłasza błąd pojedynczego artykułu. Kompilacja odbywa się w nowym katalogu `build/pdf-*`. Poprawny PDF zastępuje atomowo `manuscripts/<MSC-ID>/<MSC-ID>.pdf`; błąd pozostawia poprzedni PDF. Skrypt nie pobiera submodułów i nie publikuje plików. Skrypt używa `py -3` lub `python`, wywołuje `scripts/compile_manuscripts.py --pdf-dir <katalog> --install-pdfs`. Przy błędzie jednego artykułu kompiluje pozostałe i zwraca kod błędu. Tryb CI bez `--install-pdfs` nie zmienia źródeł. Nie nadpisuje wersjonowanych PDF. Z terminala: `build-pdfs.bat`. Eksport nie obejmuje gitlinków ani witryny Pages.

## Diagnostyka, zatrzymanie i rollback
Przy błędzie zapisz SHA, wersje narzędzi, pierwszy błąd i polecenie; usuń przyczynę, powtórz kontrolę. Zatrzymuj wyłącznie własne procesy. Zabezpiecz wyniki, odtwórz poprzedni zweryfikowany SHA i przypięte zależności w osobnym katalogu. Nie usuwaj danych i nie wykonuj force-push. W PR zapisz PASS/FAIL/NOT_RUN/UNAVAILABLE oraz decyzję właściciela. Nie zapisuj sekretów i danych uczestników.

## Panel lokalny

`python run.py` tworzy lokalne `.venv`, pobiera wyłącznie brakujące publiczne submoduły oprogramowania według przypiętych SHA i otwiera panel. `python run.py --cli` wykonuje test offline bez GUI. Zastane checkouty nie są automatycznie nadpisywane; niezgodność SHA lub lokalne zmiany blokują test. Python 3.11+, Git i Tkinter (dla GUI) są wymaganiami systemowymi. Wymaga systemowego Tkinter. Uruchamia wyłącznie test offline, pokazuje odsetek poprawnych próbek RGB i głębi oraz liczbę par; raport JSON zapisuje tylko do nowego pliku. Limit wykonania 60 s. Natywny Gazebo pozostaje osobnym trybem CLI w izolowanym środowisku. Brak automatycznej instalacji lub uruchamiania ROS 2.

Rzeczywista aparatura: [kontrakt](equipment.md) i repozytorium Devices, wyłącznie w uprawnionym środowisku. Przed podłączeniem zweryfikuj dostępność i kalibrację; nie wykonuj automatycznego sterowania.


Linux: uruchom `run.sh` dwuklikiem (jeśli menedżer plików wykonuje skrypty) albo `./run.sh` w terminalu. Skrypt jest wykonywalny, deleguje do launchera `.venv` i domyślnie otwiera panel offline. Argument `--cli` zachowuje tryb terminalowy. Jeśli menedżer otwiera tekst, wybierz Uruchom lub uruchom w terminalu.

## Obowiązkowy CI

Każdy PR do main wymaga sukcesu `python-contract`, `latex-plans` i `pages-check` na aktualnej rewizji. Brak wyniku, FAIL i SKIPPED blokują merge. Ruleset 27790351 nadal CI_NOT_ENFORCED (pusta lista statusów i bypass always, odczyt 2026-12-01); [#6](https://github.com/MatPomGit/arc-robo/issues/6) śledzi konfigurację administracyjną. Nie wymuszać niezależnego review. Zielone CI nie dowodzi egzekwowania reguły.

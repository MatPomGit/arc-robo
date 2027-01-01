# Submoduły, historia i aktualność

ARC Robo integruje publiczne projekty `msc-rgbt`, `msc-rvi` i `msc-s4d-tam` oraz stały prywatny submoduł `manuscripts/msc-hri-safety` (pobranie wymaga uprawnień). Publiczne repozytorium przechowuje tylko adres i gitlink, a dostęp do kodu pozostaje kontrolowany przez GitHub. Nazwa repozytorium i SHA są publiczne; jego treść nie jest kopiowana.

Zwykły klon nie wymaga prywatnego dostępu:

```bash
git clone https://github.com/MatPomGit/arc-robo.git
cd arc-robo
python scripts/bootstrap.py --mode reproduce
```

Uwierzytelniony współpracownik może pobrać przypięty stan:

```bash
python scripts/bootstrap.py --mode reproduce --include-private
# albo
git submodule update --init --checkout -- manuscripts/msc-hri-safety
```

Użyj wcześniej skonfigurowanego uwierzytelnienia GitHub z prawem odczytu HRI. Nie wpisuj tokenów do URL. Publiczne CI nie inicjalizuje submodułów. Bootstrap domyślnie pobiera trzy publiczne repozytoria badawcze oraz pięć komponentów oprogramowania i pomija prywatny HRI. Zwykłe `git clone --recurse-submodules` będzie próbowało pobrać również prywatne repozytorium i może zakończyć się błędem bez dostępu.

Rejestry `config/public-projects.json` i `config/legacy-dependencies.json` zawierają `submodule_path` i dokładny `snapshot_sha` zgodny z gitlinkiem. Aktualizacja migawki wymaga osobnego commitu obu wartości. Historyczne SHA źródeł poszczególnych manuskryptów pozostają w manifeście i nie są automatycznie nadpisywane. Nie używaj `submodule update --remote` w katalogu eksperymentu.

`python scripts/bootstrap.py --mode audit-live` porównuje aktualny zdalny HEAD z migawką bez zmiany checkoutu. Brak uprawnień jest raportowany jako UNAVAILABLE, nie CURRENT.

Po scaleniu zmian manuskryptów HRI lub RVI sprawdź ich zdalny `main` i przygotuj aktualizację przypiętego commitu w ARC-Robo, jeżeli jest nieaktualny. Zachowaj dokładną migawkę i przegląd PR; użyj procedury z [runbooka](runbook.md). Nie zmieniaj statusu badań na podstawie samego SHA.

Prywatny submoduł nie jest publikowany w katalogu Pages. Danych, wygenerowanych plików ani kodu z niego nie należy kopiować do publicznego repozytorium.

## Własność manuskryptów

`config/manuscript-owners.json` przypisuje 32 pozycje: 29 do submodułów, 3 do ARC. Każdy zewnętrzny manuskrypt ma ścieżkę `manuscripts/MSC-*/main.tex`; pierwotny plan może znajdować się w `arc-study-plan/`. Rejestr zawiera pokwitowania transferu 232 plików według Git blob SHA. Nie kopiuj treści prywatnych do publicznego ARC. Historyczne źródła zachowują dokładne SHA; ścieżka lokalnego planu jest aktualizowana oddzielnie. Nazwa `msc-s4d-tam` jest aktualna, a `msc-s4d` pozostaje niepotwierdzonym celem zmiany nazwy.

## Układ katalogów

`manuscripts/msc-*` to całe repozytoria źródłowe, a `manuscripts/MSC-*/main.tex` to trzy manuskrypty lokalne. `software/app-*` i `software/lib-*` to przypięte submoduły opcjonalnych komponentów, nie deklaracja zależności wykonawczej. `PROJECT_STATE.yaml` jest generowany z rejestrów i zawiera stan wszystkich pozycji. Po aktualizacji SHA należy odświeżyć metadane źródłowe i uruchomić `python scripts/update_programme_state.py`.

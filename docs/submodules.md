# Submoduły, historia i aktualność

ARC Robo integruje publiczne projekty `msc-rgbt`, `msc-rvi` i `msc-s4d-tam` oraz opcjonalny prywatny submoduł `projects/msc-hri-safety`. Publiczne repozytorium przechowuje tylko adres i gitlink, a dostęp do kodu pozostaje kontrolowany przez GitHub. Nazwa repozytorium i SHA są publiczne; jego treść nie jest kopiowana.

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
git submodule update --init --checkout -- projects/msc-hri-safety
```

Użyj wcześniej skonfigurowanego uwierzytelnienia GitHub z prawem odczytu HRI. Nie wpisuj tokenów do URL. Publiczne CI nie inicjalizuje submodułów. Bootstrap domyślnie pobiera trzy przypięte publiczne projekty i pomija prywatny HRI. Zwykłe `git clone --recurse-submodules` będzie próbowało pobrać również prywatne repozytorium i może zakończyć się błędem bez dostępu.

Rejestr `config/public-projects.json` zawiera `submodule_path` i dokładny `snapshot_sha` zgodny z gitlinkiem. Aktualizacja migawki wymaga osobnego commitu obu wartości. Historyczne SHA źródeł poszczególnych manuskryptów pozostają w manifeście i nie są automatycznie nadpisywane. Nie używaj `submodule update --remote` w katalogu eksperymentu.

`python scripts/bootstrap.py --mode audit-live` porównuje aktualny zdalny HEAD z migawką bez zmiany checkoutu. Brak uprawnień jest raportowany jako UNAVAILABLE, nie CURRENT.

Prywatny submoduł nie jest publikowany w katalogu Pages. Danych, wygenerowanych plików ani kodu z niego nie należy kopiować do publicznego repozytorium.

## Własność manuskryptów

`config/manuscript-owners.json` przypisuje 32 pozycje do repozytoriów i aktualnych przypiętych źródeł. Lokalny plan nie zastępuje źródłowego manuskryptu. Historyczny `source_manifest.json` pozostaje bez zmian. Szkice lokalne należy zachować do czasu zweryfikowanego przeniesienia ich treści do projektu źródłowego; nie są drugą wersją kanoniczną. Nazwa `msc-s4d-tam` jest aktualna, a `msc-s4d` pozostaje niepotwierdzonym celem zmiany nazwy.

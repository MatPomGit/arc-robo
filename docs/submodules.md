# Submoduły, historia i aktualność

ARC Robo zawiera opcjonalny prywatny submoduł `projects/arc-hri-safety`. Publiczne repozytorium przechowuje tylko adres i gitlink, a dostęp do kodu pozostaje kontrolowany przez GitHub. Nazwa repozytorium i SHA są publiczne; jego treść nie jest kopiowana.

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
git submodule update --init --checkout -- projects/arc-hri-safety
```

Użyj wcześniej skonfigurowanego uwierzytelnienia GitHub z prawem odczytu HRI. Nie wpisuj tokenów do URL. Publiczne CI nie inicjalizuje submodułów, a bootstrap domyślnie pomija prywatne projekty. Zwykłe `git clone --recurse-submodules` będzie próbowało pobrać również prywatne repozytorium i może zakończyć się błędem bez dostępu.

Rejestr `config/public-projects.json` zawiera `submodule_path` i dokładny `snapshot_sha` zgodny z gitlinkiem. Aktualizacja migawki wymaga osobnego commitu obu wartości. Historyczne SHA źródeł poszczególnych manuskryptów pozostają w manifeście i nie są automatycznie nadpisywane. Nie używaj `submodule update --remote` w katalogu eksperymentu.

`python scripts/bootstrap.py --mode audit-live` porównuje aktualny zdalny HEAD z migawką bez zmiany checkoutu. Brak uprawnień jest raportowany jako UNAVAILABLE, nie CURRENT.

Prywatny submoduł nie jest publikowany w katalogu Pages. Danych, wygenerowanych plików ani kodu z niego nie należy kopiować do publicznego repozytorium.

## Zmiana nazw repozytoriów

[Rejestr planowanej migracji nazw](../config/repository-renames.json) rozróżnia bieżące i docelowe nazwy. Do potwierdzenia zmiany nazwy na GitHub obowiązują dotychczasowe adresy i ścieżka submodułu. Po zmianie zweryfikować tożsamość repozytorium i dostępność przypiętych commitów. Zmienić adresy bieżących powiązań oraz ścieżkę HRI atomowo, nie zmieniając historycznych SHA w manifeście źródeł.

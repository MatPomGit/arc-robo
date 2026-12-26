# Architektura programu ARC

`arc-*` pełni funkcję portalu naukowego i rejestru źródeł dowodów. `msc-*` jest właścicielem hipotez, protokołów, analiz, danych referencyjnych i manuskryptów, a `app-*` i `lib-*` dostarczają niezależne oprogramowanie. Duże istniejące projekty nie wymagają natychmiastowego przemianowania na `msc-*`.

```text
ARC (strategia, rejestry, publiczny katalog)
  |-- config/research-lines.json                dziedziny/linie naukowe
  |-- config/public-projects.json         kanoniczne badania i ich SHA
  |-- config/manuscript-owners.json       artykuły i jeden właściciel
  |-- config/legacy-dependencies.json     aparatura, dane, app/lib
  |-- site/projects.md                tylko publicznie zatwierdzone wpisy
  |-- PROJECT_STATE.yaml              zbiorczy stan programu (generowany)
  |-- manuscripts/MSC-*              lokalne artykuły
  |-- manuscripts/msc-*              submoduły źródeł naukowych
  +-- software/app-* i lib-*         submoduły oprogramowania
```

**Niezmiennik:** jedna pozycja artykułu -> jeden `owner_project_id` -> jedno kanoniczne repozytorium. Wieloprogramowe powiązania to tagi i `related`, nie duplikaty.

**Główne programy:** `arc-neuro` (w tym `ndd/`), `arc-ai`, `arc-xr`, `arc-robo`. Nie tworzyć `arc-ndd` ani `arc-eye`. Eye tracking jest rodziną metod i narzędzi.

**Dwa widoki SHA:** `snapshot_sha` służy do odtwarzania i wersjonowania indeksu; `remote_head_sha` jest odczytywany na żywo przez narzędzie audytu i nie zastępuje automatycznie snapshotu. Nie porównywać daty `README.md` z rzeczywistym stanem zdalnego repo.

**Sprzęt:** indeks zawiera tylko `equipment_id`, `contract_path`, `validation_status`; prawdziwe kontrakty i identyfikatory fizyczne pozostają w prywatnym repozytorium `devices` (Research Autopilot może przechowywać referencje). Nie utożsamiać standardowego Quest 3 z urządzeniem do śledzenia wzroku.

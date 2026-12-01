# Kanoniczne rejestry programu

- `projects.json`: lista niezależnych projektów, także istniejących pod dawnymi nazwami. Pola każdego wpisu: `id`, `title`, `repository`, `url`, `role` (`primary`/`related`), `primary_program`, `line`, `status`, `visibility`, `public_listing`, `default_branch`, `snapshot_sha`, `pages_url`, `submodule_path`.
- `papers.json`: `id`, `title`, `owner_project_id`, `canonical_repository`, `manuscript_path`, `stage`, `doi`, `preprint_url`, `preregistration_url`. Główny `owner_project_id` jest dokładnie jeden.
- `dependencies.json`: grupy `tools`, `equipment`, `datasets`. Rekord zawiera `project_id`, `ref` i — zależnie od kategorii — wersję/commit, `equipment_id`, `contract_path` albo manifest/checksum. Brak duplikacji kontraktów aparatury.
- `config/research-lines.json`: lista `lines` z `id`, `title`, `description`. W ARC Neuro należy rozważyć `ndd`, `affect`, `cognition`, `social`, `psychometrics`; nie robić z NDD piątego ARC.

**Publiczne strony** powstają wyłącznie z projektów `public_listing=true`, `visibility=public` i potwierdzoną witryną HTTPS. Repo prywatne nie powinny być indeksowane publicznie bez wyraźnej decyzji.

- `config/legacy-dependencies.json` zawiera również `program_tools`: publiczne, opcjonalne komponenty programu z przypiętym `snapshot_sha`, rolą, liniami badawczymi i stanem licencji. Relacja `candidate` nie oznacza zależności wykonawczej. Faktyczne zależności konkretnych projektów pozostają w grupie `tools` i wymagają dowodów integracji. `declared_consumers` odzwierciedla deklarację repozytorium źródłowego, nie wynik testu zgodności.

Rejestr `config/public-projects.json` może zawierać prywatny projekt, jeżeli właściciel wyraził zgodę na ujawnienie jego nazwy, adresu i migawki. `public_listing=false` i `pages_url=null` wykluczają go z publicznego katalogu; sam gitlink nie nadaje uprawnień do źródeł. Szczegóły: [submoduły](submodules.md).

Planowane komponenty oprogramowania są zapisywane osobno jako `planned_components`. Nie mają potwierdzonego SHA i nie są aktywnymi zależnościami. Zmiany nazw repozytoriów naukowych opisuje [rejestr migracji](../config/repository-renames.json); bieżące identyfikatory nie są zmieniane przed potwierdzeniem na GitHub.

`config/manuscript-owners.json` jest bieżącym rejestrem artykułów. `manuscripts/source_manifest.json` dokumentuje historyczne źródła i nie wyznacza liczebności ani składu aktywnego portfolio. Sumy kontrolne transferów odnoszą się do historycznych dowodów, a nie do aktualnej treści manuskryptów. `PROJECT_STATE.yaml` jest deterministycznym widokiem rejestrów, nie niezależnym źródłem decyzji. `source_state` komponentu oprogramowania odnosi się do jego `PROJECT_STATE.yaml` w dokładnym przypiętym commicie; stan publikacji i dowodów nie wynika z samej obecności gitlinku. Audyt aktualności obejmuje projekty MSC, app i lib.

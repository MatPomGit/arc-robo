# ARC Robo: percepcja, nawigacja, bezpieczeństwo robotów i automatyzacja montażu

**Program naukowy:** `arc-robo`  
**Opieka naukowa:** Mateusz Pomianek

ARC Robo obejmuje badania percepcji multimodalnej robotów, autonomicznej inspekcji, predykcyjnego bezpieczeństwa interakcji człowiek–robot, teleoperacji oraz nawigacji bezzałogowej. Projekty łączy możliwość walidacji wyniku w kontekście zadania robotycznego lub procesu montażowego. Lokalna linia automatyzacji montażu obejmuje prospektywne badania obliczeniowe MSC-HUM.

## Główne kierunki badań

| Obszar | Problematyka |
| --- | --- |
| Percepcja RGB/LWIR | Integracja informacji wizyjnej i termicznej |
| Inspekcja autonomiczna | Niezawodność i weryfikacja ukończenia misji |
| Interakcja człowiek–robot | Bezpieczeństwo, komunikacja i przewidywanie ryzyka |
| Teleoperacja | Multimodalne wspomaganie operatora |
| Nawigacja UAV | Planowanie, lokalizacja i ocena działania |
| Automatyzacja montażu | Kontrola kompletności, kompletowanie, decyzje, organizacja stanowisk i harmonogramowanie |

## Manuskrypty i projekty

[Katalog artykułów](manuscripts/README.md) zawiera zakres, identyfikatory MSC i informacje o źródłach. [Rejestr właścicieli](config/manuscript-owners.json) określa bieżący skład portfolio, ścieżki i migawki. [Manifest manuskryptów](manuscripts/source_manifest.json) dokumentuje historyczne pochodzenie prac. Bieżący status i dowody poszczególnych lokalnych badań są opisane w `article.yaml`.

[Rejestr projektów](config/public-projects.json), [rejestr artykułów](config/legacy-papers.json) i [rejestr zależności](config/legacy-dependencies.json) opisują związki pomiędzy programem i jego projektami. Program ARC nie gromadzi surowych danych uczestników.

## Oprogramowanie badawcze

[Komponenty ARC Robo](software/README.md) obejmują biblioteki integracji ROS 2 i percepcji oraz aplikacje symulacyjne i diagnostyczne. Są powiązane wersjonowanymi migawkami; gotowość poszczególnych integracji podlega odrębnej walidacji.

## Lokalne PDF

Windows: uruchom `build-pdfs.bat` dwuklikiem lub w terminalu. Wymaga Pythona 3.11+, `latexmk` i `pdfinfo` (Poppler) w PATH. Kompilacja odbywa się w nowym katalogu `build/pdf-*`. Poprawny PDF zastępuje atomowo `manuscripts/<MSC-ID>/<MSC-ID>.pdf`; błąd pozostawia poprzedni PDF. Skrypt nie pobiera submodułów i nie publikuje plików. Szczegóły: [runbook](docs/runbook.md).

## Publiczna witryna

[Publiczny opis programu](site/index.md) oraz [katalog projektów](site/projects.md) powstają z wyodrębnionego katalogu `site/`. Portal może wykorzystywać logo ARC Robo w nagłówku i odrębne logo konkretnego projektu, jeżeli odpowiednie grafiki zostały zatwierdzone. Samo repozytorium nie uruchamia automatycznej publikacji Pages.

## Odtwarzalność i dostępność badań

[REPRODUCIBILITY.md](REPRODUCIBILITY.md) opisuje powiązania wersji i materiałów, [ARCHITECTURE.md](ARCHITECTURE.md) granice programu, a [RESEARCH.md](RESEARCH.md) metodologię i założenia naukowe. Warunki wykorzystania materiałów reguluje [licencja](LICENSE) i prawa do poszczególnych zasobów.

Stan wszystkich artykułów, aplikacji i bibliotek: [PROJECT_STATE.yaml](PROJECT_STATE.yaml). Submoduły źródeł naukowych są w `manuscripts/`, a oprogramowania w `software/`.

[Scenariusze integracyjne](docs/integration.md): test offline i odbiór RGB-D w izolowanym ROS 2 Jazzy/Gazebo Harmonic.

`python run.py` tworzy lokalne `.venv`, pobiera wyłącznie brakujące publiczne submoduły oprogramowania według przypiętych SHA i otwiera panel. `python run.py --cli` wykonuje test offline bez GUI. Zastane checkouty nie są automatycznie nadpisywane; niezgodność SHA lub lokalne zmiany blokują test. Python 3.11+, Git i Tkinter (dla GUI) są wymaganiami systemowymi.


Linux: uruchom `run.sh` dwuklikiem (jeśli menedżer plików wykonuje skrypty) albo `./run.sh` w terminalu. Skrypt jest wykonywalny, deleguje do launchera `.venv` i domyślnie otwiera panel offline. Argument `--cli` zachowuje tryb terminalowy. Jeśli menedżer otwiera tekst, wybierz Uruchom lub uruchom w terminalu.

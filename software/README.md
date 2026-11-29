# Oprogramowanie ARC Robo

Powiązane komponenty są rozwijane niezależnie. Poniższe repozytoria stanowią kandydatów do wykorzystania w badaniach, nie automatycznie potwierdzone zależności wykonawcze. Wersjonowany [rejestr zależności](../config/legacy-dependencies.json) przypina ich migawki, linie badawcze i stan licencji.

| Komponent | Typ | Rola w programie | Migawka |
| --- | --- | --- | --- |
| [lib-ros](https://github.com/MatPomGit/lib-ros) | Biblioteka | Wspólny adapter integracji i telemetrii ROS 2; transport komunikatów i kontrakty danych. | [740ec57f](https://github.com/MatPomGit/lib-ros/commit/740ec57fd1b878dbdaf020f63894c3527f512d40) |
| [app-ros-sim](https://github.com/MatPomGit/app-ros-sim) | Aplikacja | Środowisko testów symulacyjnych ROS 2 Jazzy i Gazebo Harmonic; nie zastępuje walidacji fizycznej. | [7f8a9bb6](https://github.com/MatPomGit/app-ros-sim/commit/7f8a9bb693f1f6e228297d90e851dfb235de7059) |
| [app-ros-monitor](https://github.com/MatPomGit/app-ros-monitor) | Aplikacja | Monitorowanie i diagnostyka telemetrii ROS 2; obowiązuje klasyfikacja danych projektu. | [f71fdbc3](https://github.com/MatPomGit/app-ros-monitor/commit/f71fdbc3091a0e54572cc708220f0c67f88cc939) |
| [robo-vision](https://github.com/MatPomGit/robo-vision) | Aplikacja | Detekcja i śledzenie markerów, estymacja pozy oraz integracja z ROS 2. | [6e8e7cec](https://github.com/MatPomGit/robo-vision/commit/6e8e7cec32648016418d25e27f4b3ec98b93c24b) |
| [alf-vis](https://github.com/MatPomGit/alf-vis) | Biblioteka | Percepcja RGB-D, detekcja, śledzenie, kalibracja i analiza jakości obrazów. | [81375593](https://github.com/MatPomGit/alf-vis/commit/813755931423e01f68b6a669ad381a3af67a699a) |

## Integracja i odtwarzalność

Projekt naukowy deklaruje faktycznie wykorzystaną wersję, SHA, konfigurację i dowody integracji. Sama obecność w katalogu nie dowodzi zgodności API, działania na fizycznym robocie ani bezpieczeństwa. Rejestr programu nie zastępuje manifestu eksperymentu. Komponenty z nierozstrzygniętą licencją wymagają decyzji przed redystrybucją. Zależności runtime pozostają w manifestach aplikacji i bibliotek.

Repozytorium HRI jest powiązane przez istniejący [manifest źródeł](../manuscripts/source_manifest.json). Dopóki dostęp publiczny nie zostanie potwierdzony, nie stanowi wymaganej zależności klonowania. Submoduły są opcjonalne i używane wyłącznie, gdy potrzebne jest wspólne odtworzenie kodu. Nie pobiera się ich automatycznie w CI.

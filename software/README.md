# Oprogramowanie ARC Robo

Powiązane komponenty są rozwijane niezależnie. Poniższe repozytoria stanowią kandydatów do wykorzystania w badaniach, nie automatycznie potwierdzone zależności wykonawcze. Wersjonowany [rejestr zależności](../config/legacy-dependencies.json) przypina ich migawki, linie badawcze i stan licencji.

| Komponent | Typ | Rola w programie | Migawka |
| --- | --- | --- | --- |
| [lib-ros](https://github.com/MatPomGit/lib-ros) | Biblioteka | Wspólny adapter integracji i telemetrii ROS 2; transport komunikatów i kontrakty danych. | [740ec57f](https://github.com/MatPomGit/lib-ros/commit/740ec57fd1b878dbdaf020f63894c3527f512d40) |
| [app-ros-sim](https://github.com/MatPomGit/app-ros-sim) | Aplikacja | Środowisko testów symulacyjnych ROS 2 Jazzy i Gazebo Harmonic; nie zastępuje walidacji fizycznej. | [7f8a9bb6](https://github.com/MatPomGit/app-ros-sim/commit/7f8a9bb693f1f6e228297d90e851dfb235de7059) |
| [app-ros-monitor](https://github.com/MatPomGit/app-ros-monitor) | Aplikacja | Monitorowanie i diagnostyka telemetrii ROS 2; obowiązuje klasyfikacja danych projektu. | [f71fdbc3](https://github.com/MatPomGit/app-ros-monitor/commit/f71fdbc3091a0e54572cc708220f0c67f88cc939) |

| [lib-prct](https://github.com/MatPomGit/lib-prct) | Biblioteka | Niezależne kontrakty ramek RGB, głębi i LWIR, statystyki poprawnych próbek oraz parowanie na wspólnym zegarze. | [42b246ae](https://github.com/MatPomGit/lib-prct/commit/42b246aeb5d7f95662e377b7071eaa811b6b1d26) |
| [app-robo-perception](https://github.com/MatPomGit/app-robo-perception) | Aplikacja | Lokalna analiza zarejestrowanych ramek, raport jakości i parowanie z wykorzystaniem lib-prct; ROS 2 i GUI planowane. | [7fe83a16](https://github.com/MatPomGit/app-robo-perception/commit/7fe83a1642f64737ae4917f10daa017dbd70bb67) |

## Warstwy percepcji

Biblioteka nie zależy od GUI, ROS 2 ani aparatury. Aplikacja korzysta z jej publicznego API; nie duplikuje algorytmów. Współrzędne, kalibracja, czas i niepewność muszą być jawne; fuzja wymaga zweryfikowanego wyrównania czasowego i przestrzennego. Wersje 0.1.0 mają testy syntetyczne offline. GUI i akwizycja ROS 2 pozostają planowane; brak wyników fizycznych i zatwierdzonego wydania.

## Integracja i odtwarzalność

Projekt naukowy deklaruje faktycznie wykorzystaną wersję, SHA, konfigurację i dowody integracji. Sama obecność w katalogu nie dowodzi zgodności API, działania na fizycznym robocie ani bezpieczeństwa. Rejestr programu nie zastępuje manifestu eksperymentu. Komponenty z nierozstrzygniętą licencją wymagają decyzji przed redystrybucją. Zależności runtime pozostają w manifestach aplikacji i bibliotek.

Repozytorium HRI jest powiązane przez [manifest źródeł](../manuscripts/source_manifest.json) oraz opcjonalny prywatny submoduł. [Instrukcja pobrania](../docs/submodules.md) wymaga osobnego dostępu do HRI. Publiczne CI nie pobiera submodułu.

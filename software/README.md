# Oprogramowanie ARC Robo

Powiązane komponenty są rozwijane niezależnie. Poniższe repozytoria stanowią kandydatów do wykorzystania w badaniach, nie automatycznie potwierdzone zależności wykonawcze. Wersjonowany [rejestr zależności](../config/legacy-dependencies.json) przypina ich migawki, linie badawcze i stan licencji.

| Komponent | Typ | Rola w programie | Migawka |
| --- | --- | --- | --- |
| [lib-ros](https://github.com/MatPomGit/lib-ros) | Biblioteka | Wspólny adapter integracji i telemetrii ROS 2; transport komunikatów i kontrakty danych. | [083923ea](https://github.com/MatPomGit/lib-ros/commit/083923ea45c9f7b72b47acb7499ebae8be555c69) |
| [app-ros-sim](https://github.com/MatPomGit/app-ros-sim) | Aplikacja | Środowisko testów symulacyjnych ROS 2 Jazzy i Gazebo Harmonic; nie zastępuje walidacji fizycznej. | [d4f07fbc](https://github.com/MatPomGit/app-ros-sim/commit/d4f07fbca218393ce2103485cec2a37700c8be9b) |
| [app-ros-monitor](https://github.com/MatPomGit/app-ros-monitor) | Aplikacja | Monitorowanie i diagnostyka telemetrii ROS 2; obowiązuje klasyfikacja danych projektu. | [288f5ed8](https://github.com/MatPomGit/app-ros-monitor/commit/288f5ed82def9ad2fa9bc3ea6467d2ecc441ced3) |
| [lib-prct](https://github.com/MatPomGit/lib-prct) | Biblioteka | Niezależne kontrakty ramek RGB, głębi i LWIR, statystyki poprawnych próbek, parowanie czasowe i model kamery otworkowej. | [52a194eb](https://github.com/MatPomGit/lib-prct/commit/52a194eb352f718a422eb9a3e0e300809f903193) |
| [app-robo-perception](https://github.com/MatPomGit/app-robo-perception) | Aplikacja | Lokalna analiza ramek, raport jakości, parowanie w CLI i opcjonalne okno Tk do wyboru pliku oraz eksportu; ROS 2 planowany. | [f2c4afdf](https://github.com/MatPomGit/app-robo-perception/commit/f2c4afdf19d9a03095804c206a3c56afe9aa4672) |

## Warstwy percepcji

Biblioteka nie zależy od GUI, ROS 2 ani aparatury. Aplikacja korzysta z jej publicznego API; nie duplikuje algorytmów. Współrzędne, kalibracja, czas i niepewność muszą być jawne; fuzja wymaga zweryfikowanego wyrównania czasowego i przestrzennego. Komponenty mają testy syntetyczne offline. Okno Tk jest dostępne, lecz jego renderowanie wymaga walidacji na stanowisku; akwizycja ROS 2 pozostaje planowana. Brak wyników fizycznych i zatwierdzonego wydania.

## Integracja i odtwarzalność

Projekt naukowy deklaruje faktycznie wykorzystaną wersję, SHA, konfigurację i dowody integracji. Sama obecność w katalogu nie dowodzi zgodności API, działania na fizycznym robocie ani bezpieczeństwa. Rejestr programu nie zastępuje manifestu eksperymentu. Własny kod wskazanych komponentów jest licencjonowany na Apache-2.0; zależności, modele, dane i kompletne obrazy kontenerów wymagają odrębnego audytu. Zależności runtime pozostają w manifestach aplikacji i bibliotek.

Repozytorium HRI jest powiązane przez [manifest źródeł](../manuscripts/source_manifest.json) oraz opcjonalny prywatny submoduł. [Instrukcja pobrania](../docs/submodules.md) wymaga osobnego dostępu do HRI. Publiczne CI nie pobiera submodułu.

Każdy z pięciu komponentów jest również przypiętym submodułem w `software/`. Stan rozwoju, wersji, walidacji i wydania jest przechowywany w `PROJECT_STATE.yaml`, z odniesieniem do dokładnego SHA źródła. Nie oznacza to automatycznej instalacji lub uruchomienia oprogramowania.

[Scenariusze integracyjne](../docs/integration.md) opisują uruchomienie przypiętego zestawu i granice dowodów.

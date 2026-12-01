# ARC Robo

ARC Robo to program badań nad percepcją robotów, inspekcją autonomiczną, bezpieczeństwem interakcji człowiek–robot oraz nawigacją systemów mobilnych.

## Kierunki badań

- Percepcja multimodalna RGB i obrazowanie termiczne LWIR.
- Autonomiczna inspekcja robotyczna i weryfikacja realizacji misji.
- Multimodalne wspomaganie teleoperacji i współpracy człowiek–robot.
- Nawigacja UAV, analiza ryzyka i planowanie działań.

## Portfolio naukowe

[Katalog manuskryptów](articles.md) udostępnia dostępne pliki PDF. [Katalog projektów](projects.md) przedstawia publicznie dostępne materiały badawcze. Prace programu obejmują koncepcje, plany eksperymentów i szkice manuskryptów. Nie stanowią one potwierdzonych wyników empirycznych.

## Oprogramowanie badawcze

Niezależne komponenty związane z kierunkami badań:

- [lib-ros](https://github.com/MatPomGit/lib-ros): Wspólny adapter integracji i telemetrii ROS 2; transport komunikatów i kontrakty danych.
- [app-ros-sim](https://github.com/MatPomGit/app-ros-sim): Środowisko testów symulacyjnych ROS 2 Jazzy i Gazebo Harmonic; nie zastępuje walidacji fizycznej.
- [app-ros-monitor](https://github.com/MatPomGit/app-ros-monitor): Monitorowanie i diagnostyka telemetrii ROS 2.

- [lib-vis](https://github.com/MatPomGit/lib-vis): Niezależne kontrakty ramek RGB, głębi i LWIR, statystyki poprawnych próbek, parowanie czasowe i model kamery otworkowej.

- [app-robo-perception](https://github.com/MatPomGit/app-robo-perception): Lokalna analiza ramek, raport jakości, parowanie w CLI i opcjonalne okno Tk do wyboru pliku oraz eksportu.

Komponenty mają charakter badawczy i nie są certyfikowanymi systemami bezpieczeństwa.

Program przygotowuje testy integracji diagnostyki ROS 2 i percepcji RGB-D w symulacji. Dane syntetyczne i odbiór symulatora nie zastępują pomiarów fizycznych ani walidacji naukowej.

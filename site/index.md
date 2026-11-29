# ARC Robo

ARC Robo to program badań nad percepcją robotów, inspekcją autonomiczną, bezpieczeństwem interakcji człowiek–robot oraz nawigacją systemów mobilnych.

## Kierunki badań

- Percepcja multimodalna RGB i obrazowanie termiczne LWIR.
- Autonomiczna inspekcja robotyczna i weryfikacja realizacji misji.
- Multimodalne wspomaganie teleoperacji i współpracy człowiek–robot.
- Nawigacja UAV, analiza ryzyka i planowanie działań.

## Portfolio naukowe

[Zatwierdzone projekty](projects.md) są prezentowane z odnośnikami do repozytoriów kanonicznych. Manuskrypty są rozwijane przez ich kanoniczne projekty; program integruje je przez przypięte migawki repozytoriów. Prace obejmują koncepcje, plany eksperymentów i szkice, nie potwierdzone wyniki. Katalog strony zawiera wyłącznie pozycje zatwierdzone do publikacji.

## Oprogramowanie badawcze

Niezależne komponenty związane z kierunkami badań:

- [lib-ros](https://github.com/MatPomGit/lib-ros): Wspólny adapter integracji i telemetrii ROS 2; transport komunikatów i kontrakty danych.
- [app-ros-sim](https://github.com/MatPomGit/app-ros-sim): Środowisko testów symulacyjnych ROS 2 Jazzy i Gazebo Harmonic; nie zastępuje walidacji fizycznej.
- [app-ros-monitor](https://github.com/MatPomGit/app-ros-monitor): Monitorowanie i diagnostyka telemetrii ROS 2; obowiązuje klasyfikacja danych projektu.

- [lib-prct](https://github.com/MatPomGit/lib-prct): Niezależne kontrakty ramek RGB, głębi i LWIR, statystyki poprawnych próbek, parowanie czasowe i model kamery otworkowej.

- [app-robo-perception](https://github.com/MatPomGit/app-robo-perception): Lokalna analiza ramek, raport jakości, parowanie w CLI i opcjonalne okno Tk do wyboru pliku oraz eksportu; ROS 2 planowany.

Są to kandydaci do integracji, nie potwierdzone wyniki eksperymentów ani certyfikowane systemy bezpieczeństwa.

## Scenariusze symulacyjne

Program przygotowuje testy integracji diagnostyki ROS 2 i percepcji RGB-D w symulacji. Dane syntetyczne i odbiór symulatora nie zastępują pomiarów fizycznych ani walidacji naukowej.

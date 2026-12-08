# Badanie MSC-HUM-P01

Wersja 1.0.0, 2026-12-08. Właściciel naukowy: Mateusz Pomianek.

**Pytanie.** Kiedy warto kupić dodatkowy odczyt, jeśli ten sam bilans części może występować przy montażu poprawnym i przy pominiętej operacji?

**Model.** Bilans to suma zapasu i pominięcia pomniejszona o stratę. Sygnał zależy od stanu pominięcia i jest obserwowany po opłaceniu. Porównano pięć reguł na tych samych stanach modelu, oddzielnie przy właściwych rozkładach i przy stałym priorze.

**Wynik główny.** Różnica oczekiwanego łącznego kosztu odczytu, przeoczeń i fałszywych alarmów w jednostkach znormalizowanych na montaż. Jednostką zestawienia jest konfiguracja modelu. Wyniki dodatkowe: częstość odczytu, warunkowa częstość przeoczeń oraz warunkowa częstość fałszywych alarmów.

Parametry, kontrasty i kontrolę modelu określa [protokół](protocol/protocol.md), przy użyciu [zamrożonej siatki](protocol/frozen.json). Wykonanie opisuje [manifest wyników](results/manifest.json). Wyniki są warunkowe względem założeń i nie pochodzą z pomiaru stanowiska.

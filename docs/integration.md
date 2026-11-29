# Integracja scenariuszy ARC Robo

Uruchamiaj na zaufanym stanowisku. Python 3.11+, Git i przypięte submoduły; bez instalacji pakietów, robotów fizycznych i pobierania danych uczestników.

```bash
python scripts/bootstrap.py --mode reproduce
python scripts/run_integration.py --mode offline
```

Tryb offline sprawdza profil percepcji symulatora, graf ROS w trybie mock oraz przetwarzanie dwóch syntetycznych ramek RGB i głębi przez aplikację i bibliotekę percepcji. Oczekuje jednej pary w tolerancji 25 ms i 50% poprawnych próbek głębi. Nie uruchamia DDS ani Gazebo. Raport JSON zawiera SHA wszystkich pięciu komponentów; opcjonalne `--output` zapisuje nowy plik.

## Scenariusz natywny RGB-D

Wyłącznie w wcześniej przygotowanym, odizolowanym środowisku testowym ROS 2 Jazzy i Gazebo Harmonic (bez sieci robotów, bez portów hosta), z checkoutem ARC i zależnościami systemowymi symulatora. Nie uruchamiać na stanowisku sterującym robotem.

```bash
export ROS_SIM_ISOLATED=1 ROS_DOMAIN_ID=87 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
python scripts/run_integration.py --mode native
```

Zmienne nie tworzą izolacji; administrator musi ją zapewnić niezależnie. Scenariusz odbiera RGB i głębię przez lib-ros, przelicza formaty ROS Image na Frame (RGB/BGR, 32FC1, padding, endian), sprawdza zgodność ramek optycznych i parowanie czasowe (250 ms to próg techniczny, nie naukowy). Monitor kontroluje obecność topiców i brak publikacji z klienta. Nie wysyła poleceń ruchu. Raport nie dowodzi kalibracji, fuzji LWIR ani walidacji fizycznej.

## Następne scenariusze

| Scenariusz | Powiązanie badawcze | Status |
| --- | --- | --- |
| RGB-D, stacjonarny | percepcja i inspekcja | implementacja, odbiór natywny oczekuje |
| Odometria, IMU, TF2, awaria mostu | inspekcja i nawigacja | istniejący test app-ros-monitor; wymaga odbioru z pinami ARC |
| RGB/LWIR i synchronizacja | percepcja | brak modelu LWIR, plan |
| Interakcje HRI | bezpieczeństwo | brak walidacji scenariusza |

Przypięte wersje ARC różnią się od niektórych deklaracji zależności w aplikacjach. Test jest odbiorem zestawu ARC, nie zastępuje walidacji własnych manifestów aplikacji ani zgody na wydanie. Nie zmieniaj statusu naukowego bez dowodów.

## Panel lokalny

`python run.py` tworzy lokalne `.venv`, pobiera wyłącznie brakujące publiczne submoduły oprogramowania według przypiętych SHA i otwiera panel. `python run.py --cli` wykonuje test offline bez GUI. Zastane checkouty nie są automatycznie nadpisywane; niezgodność SHA lub lokalne zmiany blokują test. Python 3.11+, Git i Tkinter (dla GUI) są wymaganiami systemowymi. Wymaga systemowego Tkinter. Uruchamia wyłącznie test offline, pokazuje odsetek poprawnych próbek RGB i głębi oraz liczbę par; raport JSON zapisuje tylko do nowego pliku. Limit wykonania 60 s. Natywny Gazebo pozostaje osobnym trybem CLI w izolowanym środowisku. Brak automatycznej instalacji lub uruchamiania ROS 2.

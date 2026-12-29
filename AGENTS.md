# Obowiązujące zasady agentów dla programu ARC

Czytaj po kolei: `program.json`, `PROJECT_STATE.yaml`, `RESEARCH.md`, `ARCHITECTURE.md`, `config/public-projects.json`, `config/manuscript-owners.json`, `config/legacy-papers.json`, `config/legacy-dependencies.json`, `docs/governance.md`.

1. To repozytorium **indeksuje** badania; może przechowywać oznaczone, prospektywne szkice planów naukowych w `manuscripts/`, lecz nie kopiuje źródłowych manuskryptów, wyników pomiarów, kodu `app-*` ani `lib-*`. Kanoniczny właściciel protokołu pozostaje w repozytorium źródłowym.
2. Każdy manuskrypt ma jedno repozytorium kanoniczne i jedno `project_id`; odnośniki między programami są `related`, nie drugą kopią.
3. Przed audytem aktualnego programu wykonaj `python scripts/bootstrap.py --mode audit-live` z uwierzytelnionym dostępem do repozytoriów. Raportuj `CURRENT`, `STALE` i `UNAVAILABLE` osobno. Nie opieraj aktualnej recenzji wyłącznie na starym gitlinku.
4. Przed odtworzeniem wyników użyj przypiętego commitu i manifestu eksperymentu (`--mode reproduce`). Nigdy nie zastępuj zamrożonego SNAPSHOT aktualnym `main` podczas analizy historycznej.
5. Nie czytaj ani nie publikuj danych osobowych, surowych EEG/wideo/eye tracking. Źródłem kontraktów sprzętu jest repozytorium `devices`, a sieci `homeserver-infra/docs/infrastructure/network/`.
6. Rozróżniaj `planned`, `source_written`, `tested`, `hardware_verified`, `submitted`, `published`; nie wymyślaj DOI, etyki, statystyk, potwierdzenia uploadu OSF ani dostępności urządzeń.
7. Dla każdego PR zachowuj exact SHA, audyt, limit 4 PR i 4 aktywnych gałęzi na każde ARC niezależnie, bez sumowania portfela i bramki właścicielskie. Decyzja właściciela z 13.12.2026: liczbowy limit WIP otwartych PR i gałęzi nie dotyczy kolejki artykułów AutoCzat. Każdy artykuł z rzeczywistymi zmianami może mieć własny PR i gałąź, niezależnie od innych oczekujących artykułów. Nie twórz duplikatów, zachowaj zakres, uprawnienia, CI na aktualnym HEAD, bramki merge, zgody badawcze i zero-spend. Pozostałe kolejki nadal podlegają WIP. Nie uruchamiaj niezweryfikowanych PR na stałych runnerach HomeServer/Andromeda; nie wprowadzaj dodatkowych kosztów.
8. Automatyzacje publikowania GitHub Pages, przenoszenia projektów i zmian uprawnień wymagają oddzielnej zgody. Nie twórz drugiego schedulera poza Research Autopilot.
9. Repozytoria prywatne podlegają kontroli dostępu; GitHub App jest planowanym ograniczonym odczytem, nie należy zakładać wdrożonego, nieograniczonego brokera.
10. Nie kasuj ani nie archiwizuj historycznych repozytoriów bez mapy odwołań i potwierdzenia właściciela.

11. Mateusz Pomianek musi pozostać co najmniej jednym z autorów w `CITATION.cff` i metadanych repozytorium programu; dodatkowych współautorów wolno dodawać po potwierdzeniu wkładu. Nie nadpisuj automatycznie autorstwa niezależnych prac w `msc-*`.
12. Dla repozytoriów publicznych bezpieczne, izolowane kontrole CI **mogą** korzystać z GitHub-hosted runners. Sekrety, prywatny `audit-live` i kod niezaufanych PR muszą pozostawać poza uprzywilejowanymi środowiskami. Nie traktuj dokumentacji zaplanowanego CI jako dowodu wykonania testów. Każdy PR do main wymaga pozytywnego CI na aktualnej rewizji PR; brak wyniku, SKIPPED lub FAIL blokuje merge. Nie obchodź tej bramki bypassem.

## Właściciel naukowy wszystkich własnych publikacji

Każda publikacja, szkic manuskryptu i pozycja portfolio przygotowywana w ramach własnych badań programu musi jawnie wskazywać **Mateusza Pomianka (`MatPomGit`) jako właściciela naukowego** (`scientific_owner`). Kontroluj to podczas zakładania nowej pracy i jej przeglądu w README, metadanych oraz właściwym pliku źródłowym. W deklaracji autorów uwzględnij Mateusza Pomianka, gdy jest rzeczywistym autorem publikacji; zachowaj potwierdzonych współautorów. Nie zmieniaj autorstwa prac zewnętrznych, nie dopisuj fikcyjnych współautorów i nie utożsamiaj właściciela naukowego z lokalizacją kanonicznego repozytorium, prawami autorskimi czy wyłącznym autorstwem. Pusty rejestr portfolio nie jest dowodem braku właściciela. Nie publikuj ani nie zgłaszaj prac bez odrębnych wymaganych zgód.

## Wspólny standard dokumentacji

Stosuj [standard ARC](docs/arc-standard.md) i sprawdzaj `python scripts/validate_arc_standard.py --report` oraz `python scripts/validate_documentation.py`. Własne nowe prace muszą spełniać wspólny kontrakt; zastane braki usuwać bez wymyślania dowodów.

Przy zmianie przypiętego SHA lub statusu zaktualizuj właściwy rejestr, następnie wygeneruj `PROJECT_STATE.yaml` przez `python scripts/update_programme_state.py`. Nie podnoś gotowości na podstawie samego commitu. Nie ujawniaj prywatnych danych źródłowych w publicznym stanie.

## KISS / DRY / YAGNI
Twórz wyłącznie potrzebne katalogi. Metody i wyniki przy właściwym manuskrypcie; konfiguracja w `config/`, schematy w `schemas/`, dokumentacja w `docs/`, skrypty w `scripts/`, testy i syntetyczne przykłady w `tests/`. Źródła strony: `site/`; wynik: `build/site/`. Decyzja właściciela z 2026-12-01: katalog wszystkich lokalnych publicznych manuskryptów z poprawnym i przejrzanym PDF, także szkiców, z rzeczywistym statusem naukowym. Nie kopiuj zewnętrznych źródeł ani PDF; odsyłaj do kanonicznych publicznych repozytoriów po weryfikacji praw i widoczności. Nie duplikuj metadanych. Zachowuj przypięte submoduły w `manuscripts/` i `software/`; katalogi te pełnią funkcję kanonicznych referencji.

## Runbook (obowiązkowy)
Utrzymuj [runbook](docs/runbook.md) jako kanoniczną instrukcję operacyjną. Aktualizuj go w tym samym PR co zmiana poleceń, środowiska lub procedur awaryjnych. Nie usuwaj ani nie duplikuj.

Aplikacje korzystające z rzeczywistej aparatury odwołują się do `MatPomGit/devices` jako jedynego źródła kontraktów urządzeń, kalibracji i diagnostyki. Nie powielaj kart, nie uzależniaj instalacji offline od prywatnego repo; nie publikuj jego zawartości ani danych inwentarzowych.

Aplikacje Python uruchamiaj przez lokalne `.venv` z automatycznym przygotowaniem przypiętych zależności runtime; bez globalnego pip i sudo. Launcher panelu pobiera tylko brakujące publiczne komponenty.

Dostarcz wykonywalny `run.sh` do dwukliku; deleguje do launchera `.venv` i domyślnie otwiera GUI.

## Plan realizacji manuskryptu

Przed pracą nad MSC odczytaj jego kanoniczny article.yaml, dokumentację, Issues i PR. Zachowaj istniejący plan, jeśli spełnia kontrakt; w przeciwnym razie uzupełnij go, w sekcji roadmap pliku `manuscripts/MSC-*/article.yaml` w repozytorium właściciela. Sekcja roadmap jest kanonicznym rejestrem zadań, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności, bez osobnego epiku dla artykułu. Plan zawiera indywidualne zadania w kolejności zależności, identyfikatory, status, mierzalny rezultat, kryterium odbioru, dowód ukończenia oraz następne dopuszczalne zadanie. Oddziel audyt nowości, metodologię, narzędzia, pilotaż, badanie, analizę i redakcję według potrzeb pracy; nie wymuszaj etapów nieadekwatnych. Dla IDEA/HOLD najpierw ustal wykonalność i GO/NO-GO; nie uruchamiaj pomiarów ani nie zmieniaj statusu bez zgody. Wybieraj pierwsze nieukończone zadanie z dostępnymi zależnościami i uprawnieniami; E0–E8 opisuje cykl wykonania, nie zastępuje planu naukowego. Aktualizuj dowody i stan w kanonicznym źródle w tym samym PR. Dla submodułów pracuj u właściciela, nie kopiuj planu. Brak dostępu oznacz UNAVAILABLE, brak dowodu NOT_RUN. Nie ujawniaj prywatnych planów w publicznych repozytoriach ani Pages.

## Wkład naukowy (2026-12-10)

W planach i audytach wszystkich artykułów oceniaj udokumentowaną wartość naukową zamiast bezwzględnej nowości. Wkładem może być przyrost wiedzy, rozszerzenie lub porównanie metod, replikacja, walidacja, analiza ograniczeń albo zastosowanie metody w innym kontekście.

Wskaż źródła, podobieństwa, pytanie badawcze i adekwatną metodę. Ogranicz wnioski do dowodów i zachowaj odrębność publikacji. Sama zbieżność z literaturą nie uzasadnia blokady. Oceń ponownie blokady oparte wyłącznie na nowości. Uzasadnij decyzję przed przejściem do pierwszego dopuszczalnego zadania.

Wymogi metodologiczne, etyczne, bezpieczeństwa, uprawnień, CI i publikacji pozostają w mocy. Ocena wkładu nie potwierdza wyników ani nie zastępuje zgody na pomiary, scalenie lub publikację.

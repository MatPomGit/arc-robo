# Reprodukcja MSC-HUM-P01

Badanie obliczeniowe, bez danych uczestników ani pomiarów przemysłowych. Wymagania: Python 3.10+, biblioteka standardowa; do odtworzenia rysunku opcjonalnie Matplotlib. Wersja siatki pozostaje 1.0.0, diagnostyka 1.1.0, źródło manuskryptu 1.2.1.

Uruchom z katalogu manuskryptu. Polecenia nie zapisują wyników w repozytorium:

```sh
set -eu
out=$(mktemp -d)
python3 analysis/simulate.py --out "$out"
python3 analysis/diagnose.py --out "$out/diagnostics-v1.1.0.json"
cmp results/manifest.json "$out/manifest.json"
cmp results/diagnostics-v1.1.0.json "$out/diagnostics-v1.1.0.json"
gzip -dc results/metrics.csv.gz | cmp - "$out/metrics.csv"
python3 analysis/summarize.py "$out/metrics.csv" --check-tex main.tex > "$out/secondary.csv"
printf 'Results: %s\n' "$out"
```

Oczekiwany SHA-256 nieskompresowanego CSV: `083bc0e1951679b811d6dfade46b9272cab8b643c98e3b773bffd7b00e9bcf3c`. Oczekiwane liczby konfiguracji: 972 na tryb, 1944 łącznie. W trybie dopasowanym względem bilansu: 367 popraw, 605 remisów. Przy stałym priorze: 116 pogorszeń względem bilansu i 30 względem stałego odczytu. Podział względem skalibrowanego punktu odniesienia wśród 116 przypadków: 52 tylko akwizycja, 19 tylko alarm, 45 obie. Podsumowanie z CSV oblicza średnie arytmetyczne miar warunkowych dla każdej polityki; nie są to estymaty populacyjne.

Rysunek 2 można odtworzyć z `analysis/plot_diagnostics.py` w kopii pakietu (skrypt zapisuje PDF w `figures/`). Artykuł wykorzystuje zapisany rysunek. CI kompiluje pakiet i udostępnia PDF jako artefakt `MSC-HUM-P01-pdf` powiązany z konkretną rewizją; bez publikacji. Historyczny dowód kontroli wizualnej PDF v1.2.0 znajduje się w [rejestrze odbioru](protocol/review.md). Artefakt CI ma ograniczoną retencję i nie zastępuje trwałego archiwum ani akceptacji naukowej.

Pakiet do recenzji powinien zawierać `analysis/`, `protocol/frozen.json`, `results/metrics.csv.gz`, `results/manifest.json`, `results/diagnostics-v1.1.0.json`, niniejszą instrukcję oraz kopię protokołu po usunięciu danych identyfikujących autora. Wersja do anonimowej recenzji nie powinna zawierać historii Git, nazwiska właściciela, odsyłaczy do profilu autora ani metadanych identyfikujących. Zgłoszenie i udostępnienie pakietu pozostają osobnym etapem po odbiorze.

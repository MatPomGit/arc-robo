# MSC-HUM-P01: Paradoks nadmiarowej śrubki

*Tytuł angielski: The Leftover Screw Paradox: When Does an Independent Check Pay for Itself?*

Właściciel naukowy (scientific_owner): Mateusz Pomianek (MatPomGit). Repozytorium kanoniczne: MatPomGit/arc-robo.

**Stan:** manuskrypt v1.1.0, badanie obliczeniowe wykonane; odbiór naukowy oczekuje. Pytanie: kiedy warto dokupić niezależny odczyt, jeśli ten sam bilans części ma różne przyczyny?

[Manuskrypt LaTeX](main.tex) · [PDF v1.1.0](MSC-HUM-P01_v1.1.0.pdf) · [Roadmapa](ROADMAP.md) · [Protokół](protocol/protocol.md) · [Diagnoza niedopasowania](results/diagnostics-v1.1.0.json) · [Manifest](results/manifest.json) · [TiAM](journal-targets.md).

Odtworzenie z katalogu repozytorium: `python3 manuscripts/MSC-HUM-P01/analysis/simulate.py --out /wybrany/katalog`. Skrypt używa biblioteki standardowej Python 3.10+ i sprawdza zamrożoną konfigurację.

Analiza diagnostyczna: `python3 manuscripts/MSC-HUM-P01/analysis/diagnose.py`. Dotyczy tej samej siatki, bez zmiany protokołu. Skrypt `analysis/plot_diagnostics.py` wymaga Matplotlib wyłącznie do odtworzenia rysunku; kompilacja artykułu korzysta z zapisanego pliku PDF rysunku.

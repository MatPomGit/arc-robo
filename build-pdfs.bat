@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0." || exit /b 1

py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if errorlevel 1 (
    python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
    if errorlevel 1 (
        echo ERROR: Python 3.11 or newer is required.
        popd
        exit /b 1
    )
    set "PYTHON_CMD=python"
) else (
    set "PYTHON_CMD=py -3"
)

:choose_output
set "PDF_DIR=build\pdf-%RANDOM%-%RANDOM%"
if exist "%PDF_DIR%" goto choose_output

%PYTHON_CMD% -B scripts\compile_manuscripts.py --pdf-dir "%PDF_DIR%" --install-pdfs
set "RESULT=%ERRORLEVEL%"
if "%RESULT%"=="0" echo PDF updated under manuscripts\ ^(build: "%CD%\%PDF_DIR%"^)
popd
exit /b %RESULT%

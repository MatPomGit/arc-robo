@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0." || exit /b 1

set "NO_PAUSE=0"
if /I "%~1"=="--no-pause" set "NO_PAUSE=1"

echo ========================================
echo   ARC Robo - Build Manuscript PDFs
echo ========================================
echo.

py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
if errorlevel 1 (
    python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>nul
    if errorlevel 1 (
        echo ERROR: Python 3.11 or newer is required.
        set "RESULT=1"
        goto finish
    )
    set "PYTHON_CMD=python"
) else (
    set "PYTHON_CMD=py -3"
)

where latexmk >nul 2>nul
if errorlevel 1 (
    echo ERROR: latexmk not found in PATH. Install MiKTeX or TeX Live.
    set "RESULT=1"
    goto finish
)

where pdfinfo >nul 2>nul
if errorlevel 1 (
    echo ERROR: pdfinfo not found in PATH. Install Poppler and add it to PATH.
    set "RESULT=1"
    goto finish
)

:choose_output
set "PDF_DIR=build\pdf-%RANDOM%-%RANDOM%"
if exist "%PDF_DIR%" goto choose_output

echo Compiling local manuscripts into "%CD%\%PDF_DIR%"...
echo.
%PYTHON_CMD% -B scripts\compile_manuscripts.py --pdf-dir "%PDF_DIR%" --install-pdfs
set "RESULT=%ERRORLEVEL%"

echo.
if "%RESULT%"=="0" (
    echo SUCCESS: PDFs updated under manuscripts\ ^(build: "%CD%\%PDF_DIR%"^)
) else (
    echo FAILED: PDF build exited with code %RESULT%.
)

:finish
popd
if "%NO_PAUSE%"=="0" (
    echo.
    pause
)
exit /b %RESULT%

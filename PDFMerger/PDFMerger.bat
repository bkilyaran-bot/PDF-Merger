@echo off
setlocal

if "%~1"=="" (
    echo Usage: drag and drop PDF files onto this bat file, or run:
    echo   PDFMerger.bat file1.pdf file2.pdf [file3.pdf ...]
    echo.
    echo Output: merged.pdf will be created in the same folder as the first input file.
    pause
    exit /b 1
)

python "%~dp0PDFMerger.py" %*
if errorlevel 1 (
    echo.
    echo An error occurred.
    pause
    exit /b 1
)

echo.
pause

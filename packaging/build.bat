@echo off
REM Build the single-file Felt Sharpener executable for Windows.
REM Output: dist\FeltSharpener.exe. Build tools go in a throwaway venv; the result needs no Python.
cd /d "%~dp0\.."
python -m venv .build-venv || py -3 -m venv .build-venv || exit /b 1
.build-venv\Scripts\python -m pip install --quiet --upgrade pip || exit /b 1
.build-venv\Scripts\python -m pip install --quiet "pyinstaller>=6,<7" || exit /b 1
.build-venv\Scripts\pyinstaller --noconfirm --clean --distpath dist --workpath build\pyinstaller packaging\felt-sharpener.spec || exit /b 1
echo Built dist\FeltSharpener.exe

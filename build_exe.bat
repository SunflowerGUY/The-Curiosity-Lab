@echo off
rem Builds a single portable "The Curiosity Lab" EXE (no Python needed to run it).
rem Output: dist\THE CURIOSITY LAB_v<version>.exe
rem For a new version, change VER below.
rem Add /schools for the schools edition (no coffee support); /nopause to not wait at the end.
setlocal
cd /d "%~dp0"
set VER=1-2-W
set NAME=THE CURIOSITY LAB_v%VER%
set OUT=%NAME%
set STD=JJ-The-Curiosity-Lab
set EXTRA=
set NOPAUSE=
set SCHOOLS=
for %%a in (%*) do (
    if /i "%%a"=="/schools" set SCHOOLS=1
    if /i "%%a"=="/nopause" set NOPAUSE=1
)
if defined SCHOOLS (
    set OUT=%NAME%_SCHOOLS
    set STD=JJ-The-Curiosity-Lab-Schools
    set EXTRA=--add-data schools\schools.flag;.
)

set PY=python
python --version >nul 2>&1 || set PY=py

%PY% -m PyInstaller --noconfirm --clean --onefile --windowed ^
    --collect-data customtkinter ^
    --add-data "images;images" --add-data "sounds;sounds" ^
    --add-data "splash_06.jpg;." --add-data "moon.png;." ^
    --add-data "ARTWORK\Curiosity Lab Icon.ico;ARTWORK" --icon "ARTWORK\Curiosity Lab Icon.ico" ^
    --add-data "ARTWORK\CuriostyLAB ICON.png;ARTWORK" ^
    --exclude-module torch --exclude-module torchvision --exclude-module cv2 ^
    --exclude-module pandas --exclude-module skimage --exclude-module numba ^
    --exclude-module llvmlite --exclude-module sympy --exclude-module IPython ^
    --exclude-module PyQt5 --exclude-module PyQt6 --exclude-module PySide2 ^
    --exclude-module PySide6 --exclude-module dash --exclude-module plotly ^
    %EXTRA% --name "%OUT%" "%NAME%.py" || goto :fail

rem The standard name, which never changes: always the latest build
copy /y "dist\%OUT%.exe" "dist\%STD%.exe" >nul || goto :fail

rem Tidy up build leftovers
rmdir /s /q build 2>nul
del /q "%OUT%.spec" 2>nul

echo.
echo Done: "%~dp0dist\%OUT%.exe"
echo  and: "%~dp0dist\%STD%.exe"
goto :end

:fail
echo.
echo Build FAILED.
exit /b 1

:end
if not defined NOPAUSE pause

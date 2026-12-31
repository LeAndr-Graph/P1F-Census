@echo off
REM Build the catalog atomicity scanner -> atomcat.exe
REM   atomcat.exe <catalog or result file>   (DUMP=1 prints each atomic square)
cd /d "%~dp0"
where cl >nul 2>&1 && goto build
set VSW="%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
set VSDIR=
if exist %VSW% for /f "usebackq delims=" %%I in (`%VSW% -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VSDIR=%%I
if not defined VSDIR (echo Visual Studio with the C++ tools was not found & exit /b 1)
call "%VSDIR%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
:build
cl /nologo /O2 /EHsc /std:c++17 /Fe:atomcat.exe atomic_latin_catalog.cpp

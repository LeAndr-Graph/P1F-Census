@echo off
REM Build the uniform 1-factorization search -> knu1f.exe (formerly k18u1f; any even N 4..32)
REM   knu1f.exe N type [rows] [threads]    e.g. knu1f.exe 18 4.14   (see knu1f_README.md)
cd /d "%~dp0"
where cl >nul 2>&1 && goto build
set VSW="%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
set VSDIR=
if exist %VSW% for /f "usebackq delims=" %%I in (`%VSW% -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VSDIR=%%I
if not defined VSDIR (echo Visual Studio with the C++ tools was not found & exit /b 1)
call "%VSDIR%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
:build
cl /nologo /O2 /arch:AVX2 /EHsc /std:c++17 /Fe:knu1f.exe knu1f.cpp

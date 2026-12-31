@echo off
REM Build the RESULT-file validator -> p1f_check.exe
REM   p1f_check.exe <result.txt> [--quiet]   : every record a P1F, |Aut| recomputed, duplicate classes found
cd /d "%~dp0"
where cl >nul 2>&1 && goto build
set VSW="%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
set VSDIR=
if exist %VSW% for /f "usebackq delims=" %%I in (`%VSW% -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VSDIR=%%I
if not defined VSDIR (echo Visual Studio with the C++ tools was not found & exit /b 1)
call "%VSDIR%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
:build
cl /nologo /O2 /EHsc /std:c++17 /Fe:p1f_check.exe p1f_check.cpp

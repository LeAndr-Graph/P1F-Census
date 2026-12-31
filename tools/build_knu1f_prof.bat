@echo off
REM Profiling build of knu1f: same flags + debug symbols -> knu1f_prof.exe / knu1f_prof.pdb
cd /d "%~dp0"
where cl >nul 2>&1 && goto build
set VSW="%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
set VSDIR=
if exist %VSW% for /f "usebackq delims=" %%I in (`%VSW% -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set VSDIR=%%I
if not defined VSDIR (echo Visual Studio with the C++ tools was not found & exit /b 1)
call "%VSDIR%\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
:build
cl /nologo /O2 /Zi /arch:AVX2 /EHsc /std:c++17 /Fe:knu1f_prof.exe /Fd:knu1f_prof_c.pdb knu1f.cpp /link /DEBUG /PDB:knu1f_prof.pdb

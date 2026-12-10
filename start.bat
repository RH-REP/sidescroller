@echo off
rem Windows launcher for sidescroller. Double-click to open.
rem Opens index.html in the default browser. Progress is kept in the browser (localStorage).
setlocal
cd /d "%~dp0"
if not defined APP_START_UPDATED if exist "%~dp0update.bat" (
  call "%~dp0update.bat" --auto
  set "APP_START_UPDATED=1"
  call "%~f0" %*
  exit /b
)
if not exist "%~dp0index.html" (
  echo index.html was not found. Run update.bat to get the files.
  pause
  exit /b 1
)
start "" "%~dp0index.html"
endlocal

@echo off
rem Previsualiza la web en local con los apuntes de BIU del repo privado.
rem Copia ..\privado\biu\utXX\apuntes -> docs\12biu\utXX (carpeta ignorada por git)
rem y lanza "mkdocs serve". Las soluciones nunca se copian.
chcp 65001 >nul
cd /d "%~dp0"

set "PRIV=..\privado\biu"
if not exist "%PRIV%" (
  echo No encuentro %PRIV%. El repo privado debe estar junto a systems.
  pause & exit /b 1
)

for %%U in (ut01 ut02 ut03 ut04 ut05) do (
  if exist "%PRIV%\%%U\apuntes" (
    robocopy "%PRIV%\%%U\apuntes" "docs\12biu\%%U" /MIR /XF .gitkeep /NFL /NDL /NJH /NJS /NP >nul
    echo Copiados apuntes de %%U
  )
)

rem Contrasenas de prueba si no estan definidas (solo para ver la web en local)
if not defined PASS_ADD set "PASS_ADD=local"
if not defined PASS_BIU set "PASS_BIU=local"
if not defined PASS_DJK set "PASS_DJK=local"

rem Guarda la cache de cifrado para que la previsualizacion no la modifique
copy /y encryptcontent.cache "%TEMP%\encryptcontent.cache.bak" >nul

echo.
echo Abre http://127.0.0.1:8000  (Ctrl+C para parar)
mkdocs serve

copy /y "%TEMP%\encryptcontent.cache.bak" encryptcontent.cache >nul

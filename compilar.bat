@echo off
rem Gera dist\Instalar-MonsterProm-PTBR.exe (requer Python 3.11+ no PATH)
python -m venv .venv || goto :erro
.venv\Scripts\python -m pip install pyinstaller || goto :erro
.venv\Scripts\pyinstaller --noconfirm --clean --onefile --console --name Instalar-MonsterProm-PTBR --add-data "dados;dados" --paths . instalar.py || goto :erro
echo.
echo Pronto: dist\Instalar-MonsterProm-PTBR.exe
exit /b 0
:erro
echo Falhou.
exit /b 1

@echo off
REM ===================================================================
REM  Serventia Audio e Video - iniciar a aplicacao (Windows)
REM  Basta dar dois cliques neste arquivo.
REM ===================================================================
cd /d "%~dp0"

echo Instalando/atualizando as dependencias (so demora na primeira vez)...
pip install -r requirements.txt

echo.
echo Iniciando a aplicacao... O navegador vai abrir em instantes.
echo Para encerrar, feche esta janela.
echo.
python app.py

pause

@echo off
echo.
echo  ==========================================
echo    GenAI Observatory - Iniciando tudo...
echo  ==========================================
echo.

cd /d c:\Users\joao\genai-observatory
call venv\Scripts\activate.bat

echo [1/3] Rodando avaliacao do agente...
python evaluator/evaluator.py
echo.

echo [2/3] Registrando metricas no MLflow...
python evaluator/mlflow_tracker.py
echo.

echo [3/3] Abrindo Dashboard e MLflow...
echo.
echo  Acesse o Dashboard em: http://localhost:8501
echo  Acesse o MLflow em:    http://127.0.0.1:5000
echo.

start cmd /k "call venv\Scripts\activate.bat && mlflow ui"
timeout /t 3 /nobreak > nul
start cmd /k "call venv\Scripts\activate.bat && streamlit run dashboard/app.py"

echo  Tudo iniciado! Verifique os dois navegadores.
pause

@echo off
echo.
echo ==========================================
echo   GenAI Observatory - Iniciando tudo...
echo ==========================================
echo.

call venv\Scripts\activate.bat

echo [1/3] Rodando avaliacao do agente...
python evaluator/evaluator.py

echo.
echo [2/3] Registrando metricas no MLflow...
python evaluator/mlflow_tracker.py

echo.
echo [3/3] Iniciando Dashboard e MLflow UI...
echo.
echo  Dashboard: http://localhost:8501
echo  MLflow:    http://127.0.0.1:5000
echo.

start cmd /k "venv\Scripts\activate.bat && mlflow ui"
timeout /t 3 /nobreak > nul
start cmd /k "venv\Scripts\activate.bat && streamlit run dashboard/app.py"

echo.
echo Tudo iniciado! Abrindo navegadores...
timeout /t 5 /nobreak > nul
start http://localhost:8501
start http://127.0.0.1:5000

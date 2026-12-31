@echo off
echo Installing required packages...
python -m pip install -r requirements.txt

echo.
echo Starting the chatbot server...
echo.
python run_server.py

pause
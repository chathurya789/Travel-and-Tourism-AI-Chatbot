@echo off
echo Installing required packages...
python -m pip install Flask==2.0.1 pandas==1.4.0 Werkzeug==2.0.3 flask-cors==4.0.0

echo.
echo Starting the chatbot server in debug mode...
echo.
python start_debug.py

pause
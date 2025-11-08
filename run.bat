@echo off
echo ========================================
echo    IPL Fantasy League - Office Edition
echo ========================================
echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting IPL Fantasy app...
echo Open your browser and go to: http://localhost:5000
echo.
python app.py

pause
@echo off
echo ==================================================================
echo     THAN SO HOC AI - ADMIN INTERFACE
echo ==================================================================
echo Giao dien day du voi tinh nang quan ly
echo ==================================================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat
python -m streamlit run app/ui/streamlit_admin_app.py

pause




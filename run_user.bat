@echo off
echo ==================================================================
echo     THAN SO HOC AI - USER INTERFACE
echo ==================================================================
echo Giao dien dep va don gian danh cho nguoi dung cuoi
echo ==================================================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat
python -m streamlit run app/ui/streamlit_user_app.py

pause




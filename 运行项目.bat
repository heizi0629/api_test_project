@echo off
cd /d C:\Users\1\Desktop
set JAVA_HOME=C:\Program Files\Java\jdk-21.0.10
set PATH=%JAVA_HOME%\bin;%PATH%
cd api_test_project
pytest test_weather.py -v --alluredir=allure-results
"C:\allure\allure-2.39.0\bin\allure.bat" serve allure-results
pause

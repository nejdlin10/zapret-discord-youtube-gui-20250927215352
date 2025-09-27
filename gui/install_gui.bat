@echo off
chcp 65001 > nul
echo ===============================================
echo    Zapret Discord YouTube GUI - Установка
echo ===============================================
echo.

:: Проверяем права администратора
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ВНИМАНИЕ: Для полной функциональности рекомендуется запуск от имени администратора
    echo Некоторые функции автозапуска могут быть недоступны
    echo.
    pause
)

:: Проверяем наличие Python
echo Проверка Python...
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ОШИБКА: Python не найден!
    echo.
    echo Пожалуйста, установите Python 3.8 или новее:
    echo https://www.python.org/downloads/
    echo.
    echo Убедитесь, что Python добавлен в PATH
    pause
    exit /b 1
)

:: Получаем версию Python
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Найден Python %PYTHON_VERSION%

:: Проверяем минимальную версию (упрощенно)
echo %PYTHON_VERSION% | findstr /r "^3\.[8-9]\|^3\.1[0-9]\|^[4-9]\." >nul
if %errorLevel% neq 0 (
    echo ПРЕДУПРЕЖДЕНИЕ: Рекомендуется Python 3.8 или новее
    echo Текущая версия: %PYTHON_VERSION%
    echo.
)

:: Проверяем наличие pip
echo Проверка pip...
python -m pip --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ОШИБКА: pip не найден!
    echo Попробуйте переустановить Python с включенным pip
    pause
    exit /b 1
)

:: Устанавливаем зависимости
echo.
echo Установка зависимостей...
echo ===============================================

python -m pip install --upgrade pip
if %errorLevel% neq 0 (
    echo ПРЕДУПРЕЖДЕНИЕ: Не удалось обновить pip
)

python -m pip install -r requirements.txt
if %errorLevel% neq 0 (
    echo ОШИБКА: Не удалось установить зависимости!
    echo.
    echo Попробуйте установить вручную:
    echo python -m pip install requests psutil pywin32 pillow pystray
    pause
    exit /b 1
)

:: Создаем ярлык на рабочем столе
echo.
echo Создание ярлыка...
set "DESKTOP=%USERPROFILE%\Desktop"
set "SCRIPT_DIR=%~dp0"
set "PYTHON_SCRIPT=%SCRIPT_DIR%zapret_gui.py"

:: Создаем VBS скрипт для создания ярлыка
echo Set oWS = WScript.CreateObject("WScript.Shell") > "%TEMP%\create_shortcut.vbs"
echo sLinkFile = "%DESKTOP%\Zapret GUI.lnk" >> "%TEMP%\create_shortcut.vbs"
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> "%TEMP%\create_shortcut.vbs"
echo oLink.TargetPath = "python" >> "%TEMP%\create_shortcut.vbs"
echo oLink.Arguments = """%PYTHON_SCRIPT%""" >> "%TEMP%\create_shortcut.vbs"
echo oLink.WorkingDirectory = "%SCRIPT_DIR%" >> "%TEMP%\create_shortcut.vbs"
echo oLink.Description = "Zapret Discord YouTube GUI" >> "%TEMP%\create_shortcut.vbs"
echo oLink.Save >> "%TEMP%\create_shortcut.vbs"

cscript //nologo "%TEMP%\create_shortcut.vbs"
del "%TEMP%\create_shortcut.vbs"

if exist "%DESKTOP%\Zapret GUI.lnk" (
    echo Ярлык создан на рабочем столе
) else (
    echo ПРЕДУПРЕЖДЕНИЕ: Не удалось создать ярлык
)

:: Создаем папку для логов
if not exist "logs" mkdir logs

:: Создаем конфигурационный файл по умолчанию
if not exist "config.json" (
    echo Создание конфигурации по умолчанию...
    echo { > config.json
    echo   "last_strategy": "general.bat", >> config.json
    echo   "auto_start_on_launch": false, >> config.json
    echo   "minimize_to_tray": true, >> config.json
    echo   "check_updates": true, >> config.json
    echo   "theme": "default" >> config.json
    echo } >> config.json
)

:: Проверяем наличие основных файлов zapret
echo.
echo Проверка файлов zapret...
if not exist "..\general.bat" (
    echo ПРЕДУПРЕЖДЕНИЕ: Файл general.bat не найден в родительской папке
    echo Убедитесь, что GUI находится в папке gui внутри zapret-discord-youtube
)

if not exist "..\bin\winws.exe" (
    echo ПРЕДУПРЕЖДЕНИЕ: Файл winws.exe не найден
    echo Убедитесь, что все файлы zapret распакованы правильно
)

if not exist "..\lists\list-general.txt" (
    echo ПРЕДУПРЕЖДЕНИЕ: Файл list-general.txt не найден
    echo Некоторые функции могут работать некорректно
)

echo.
echo ===============================================
echo           Установка завершена!
echo ===============================================
echo.
echo Для запуска GUI используйте:
echo 1. Ярлык "Zapret GUI" на рабочем столе
echo 2. Или выполните: python zapret_gui.py
echo.
echo Рекомендации:
echo - Запускайте от имени администратора для полной функциональности
echo - Убедитесь, что антивирус не блокирует WinDivert
echo - Включите Secure DNS в браузере
echo.

:: Предлагаем запустить GUI
set /p "LAUNCH=Запустить GUI сейчас? (y/n): "
if /i "%LAUNCH%"=="y" (
    echo Запуск GUI...
    start python zapret_gui.py
) else if /i "%LAUNCH%"=="yes" (
    echo Запуск GUI...
    start python zapret_gui.py
)

echo.
echo Нажмите любую клавишу для выхода...
pause >nul
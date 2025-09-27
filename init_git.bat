@echo off
chcp 65001 > nul
echo ===============================================
echo    Инициализация Git репозитория
echo ===============================================
echo.

:: Проверяем наличие git
git --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ОШИБКА: Git не найден!
    echo Установите Git: https://git-scm.com/download/win
    pause
    exit /b 1
)

:: Инициализируем репозиторий
echo Инициализация git репозитория...
git init

:: Добавляем все файлы
echo Добавление файлов...
git add .

:: Создаем первый коммит
echo Создание первого коммита...
git commit -m "Initial commit: Zapret Discord YouTube with GUI

- Added GUI application with tkinter interface
- Windows 11 autostart support (Task Scheduler, Registry, Services)
- Real-time monitoring and diagnostics
- Network testing for Discord and YouTube
- Domain and IP list editor
- Automatic problem diagnosis
- Easy installation with install_gui.bat
- Comprehensive documentation"

:: Настраиваем удаленный репозиторий
echo.
echo Настройка удаленного репозитория...
echo Введите URL вашего GitHub репозитория:
echo Пример: https://github.com/nejdlin10/zapret-discord-youtube-gui.git
set /p "REPO_URL=URL: "

if "%REPO_URL%"=="" (
    echo Пропуск настройки удаленного репозитория
    goto :end
)

git remote add origin %REPO_URL%

:: Отправляем в GitHub
echo.
echo Отправка в GitHub...
echo При запросе введите ваши данные:
echo Username: nejdlin10
echo Password: <YOUR_GITHUB_TOKEN>
echo.

git push -u origin main

if %errorLevel% equ 0 (
    echo.
    echo ✅ Успешно! Репозиторий создан и код загружен в GitHub
    echo Ссылка: %REPO_URL%
) else (
    echo.
    echo ❌ Ошибка при отправке в GitHub
    echo Проверьте URL репозитория и права доступа
)

:end
echo.
echo ===============================================
echo           Инициализация завершена
echo ===============================================
echo.
echo Следующие шаги:
echo 1. Создайте репозиторий на GitHub (если еще не создан)
echo 2. Запустите этот скрипт еще раз с правильным URL
echo 3. Создайте первый релиз
echo.
pause
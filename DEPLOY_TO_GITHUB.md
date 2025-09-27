# 🚀 Развертывание Zapret GUI в GitHub

## Пошаговая инструкция

### 1. Подготовка репозитория

```bash
# Перейдите в папку проекта
cd zapret-discord-youtube

# Инициализируйте git репозиторий (если еще не сделано)
git init

# Добавьте все файлы
git add .

# Создайте первый коммит
git commit -m "Initial commit: Zapret Discord YouTube with GUI"
```

### 2. Создание репозитория на GitHub

#### Вариант A: Через веб-интерфейс
1. Откройте https://github.com
2. Войдите в аккаунт `nejdlin10`
3. Нажмите "New repository"
4. Название: `zapret-discord-youtube-gui`
5. Описание: `Zapret Discord YouTube with GUI for Windows 11`
6. Выберите "Public" или "Private"
7. НЕ добавляйте README, .gitignore, license (у нас уже есть)
8. Нажмите "Create repository"

#### Вариант B: Через GitHub CLI
```bash
# Установите GitHub CLI
# https://cli.github.com/

# Авторизуйтесь
gh auth login

# Создайте репозиторий
gh repo create zapret-discord-youtube-gui --public --description "Zapret Discord YouTube with GUI for Windows 11"
```

### 3. Настройка удаленного репозитория

```bash
# Добавьте удаленный репозиторий
git remote add origin https://github.com/nejdlin10/zapret-discord-youtube-gui.git

# Проверьте настройки
git remote -v
```

### 4. Загрузка кода

```bash
# Отправьте код в GitHub
git push -u origin main

# Если ветка называется master:
# git push -u origin master
```

### 5. Настройка аутентификации

#### Если используете токен:
```bash
# При запросе пароля введите ваш токен
Username: nejdlin10
Password: <YOUR_GITHUB_TOKEN>
```

#### Или настройте git credential helper:
```bash
# Сохранить токен в git
git config --global credential.helper store

# При первом push введите токен, он сохранится
```

### 6. Создание релиза

```bash
# Создайте тег для версии
git tag -a v1.0.0 -m "Release v1.0.0: Initial GUI release"

# Отправьте тег
git push origin v1.0.0

# Создайте релиз через веб-интерфейс GitHub
# https://github.com/nejdlin10/zapret-discord-youtube-gui/releases/new
```

## 📋 Структура репозитория

```
zapret-discord-youtube-gui/
├── README.md                    # Главное описание
├── LICENSE.txt                  # Лицензия MIT
├── .gitignore                   # Игнорируемые файлы
├── general*.bat                 # Стратегии zapret
├── service.bat                  # Служебные скрипты
├── bin/                         # Исполняемые файлы
├── lists/                       # Списки доменов и IP
├── gui/                         # 🎯 GUI приложение
│   ├── zapret_gui.py           # Основное приложение
│   ├── install_gui.bat         # Установщик
│   ├── requirements.txt        # Зависимости
│   ├── utils/                  # Утилиты
│   └── docs/                   # Документация
└── docs/                        # Общая документация
```

## 🔧 Настройка .gitignore

Создайте файл `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# GUI specific
gui/logs/
gui/temp/
gui/config_local.json
*.log

# Windows
Thumbs.db
ehthumbs.db
Desktop.ini
$RECYCLE.BIN/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Temporary files
*.tmp
*.bak
*.backup
```

## 📝 Обновление README.md

Обновите главный README.md:

```markdown
# Zapret Discord YouTube GUI

Графический интерфейс для zapret-discord-youtube с поддержкой автозапуска в Windows 11.

## 🚀 Быстрая установка

1. Скачайте [последний релиз](https://github.com/nejdlin10/zapret-discord-youtube-gui/releases)
2. Распакуйте архив
3. Перейдите в папку `gui`
4. Запустите `install_gui.bat` от имени администратора

## 📖 Документация

- [GUI Документация](gui/README_GUI.md)
- [Быстрый старт](gui/QUICK_START.md)
- [Оригинальный zapret](https://github.com/bol-van/zapret)

## 🎯 Особенности

- 🖥️ Современный графический интерфейс
- 🚀 Автозапуск в Windows 11
- 🧪 Тестирование Discord и YouTube
- 📊 Мониторинг в реальном времени
- 📝 Управление списками доменов

## 📄 Лицензия

MIT License - см. [LICENSE.txt](LICENSE.txt)
```

## 🏷️ Создание релиза

1. Перейдите на https://github.com/nejdlin10/zapret-discord-youtube-gui/releases
2. Нажмите "Create a new release"
3. Tag version: `v1.0.0`
4. Release title: `Zapret GUI v1.0.0 - Initial Release`
5. Описание:
```markdown
## 🎉 Первый релиз Zapret GUI!

### ✨ Новые возможности
- 🖥️ Графический интерфейс для zapret-discord-youtube
- 🚀 Автозапуск в Windows 11 (Task Scheduler, реестр, службы)
- 🧪 Тестирование Discord и YouTube
- 📊 Мониторинг статуса в реальном времени
- 📝 Редактор списков доменов и IP адресов
- 🔧 Автоматическая диагностика проблем

### 📦 Установка
1. Скачайте архив `zapret-gui-v1.0.0.zip`
2. Распакуйте в папку без кириллицы
3. Перейдите в папку `gui`
4. Запустите `install_gui.bat` от имени администратора

### 📋 Требования
- Windows 10/11
- Python 3.8+
- Права администратора (рекомендуется)

### 🐛 Известные проблемы
- Антивирусы могут блокировать WinDivert
- Требуются права администратора для автозапуска

### 📖 Документация
- [Полная документация](gui/README_GUI.md)
- [Быстрый старт](gui/QUICK_START.md)
```

6. Прикрепите архив с проектом
7. Нажмите "Publish release"

## 🔄 Автоматизация через GitHub Actions

Создайте `.github/workflows/release.yml`:

```yaml
name: Create Release

on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: windows-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        cd gui
        pip install -r requirements.txt
        pip install pyinstaller
    
    - name: Build executable
      run: |
        cd gui
        python build_exe.py
    
    - name: Create archive
      run: |
        Compress-Archive -Path . -DestinationPath zapret-gui-${{ github.ref_name }}.zip
    
    - name: Create Release
      uses: actions/create-release@v1
      env:
        GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
      with:
        tag_name: ${{ github.ref }}
        release_name: Zapret GUI ${{ github.ref }}
        draft: false
        prerelease: false
    
    - name: Upload Release Asset
      uses: actions/upload-release-asset@v1
      env:
        GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
      with:
        upload_url: ${{ steps.create_release.outputs.upload_url }}
        asset_path: ./zapret-gui-${{ github.ref_name }}.zip
        asset_name: zapret-gui-${{ github.ref_name }}.zip
        asset_content_type: application/zip
```

## 🛡️ Безопасность

### Защита токена
- Никогда не коммитьте токены в код
- Используйте GitHub Secrets для CI/CD
- Регулярно обновляйте токены

### Настройка прав токена
Ваш токен должен иметь права:
- `repo` - полный доступ к репозиториям
- `workflow` - для GitHub Actions

## 📞 Поддержка

После создания репозитория:
1. Включите Issues для обратной связи
2. Настройте Discussions для сообщества
3. Добавьте Contributing guidelines
4. Создайте шаблоны для Issues и PR

## 🎯 Следующие шаги

1. Создайте репозиторий
2. Загрузите код
3. Создайте первый релиз
4. Поделитесь ссылкой с сообществом
5. Соберите обратную связь
6. Планируйте обновления
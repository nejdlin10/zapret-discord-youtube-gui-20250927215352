# 🎯 Zapret Discord YouTube GUI

**Графический интерфейс для управления zapret-discord-youtube с поддержкой автозапуска в Windows 11**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%2011-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Особенности

- 🖥️ **Современный GUI** - Интуитивный интерфейс на tkinter
- 🚀 **Автозапуск Windows 11** - Поддержка Task Scheduler, реестра и служб
- 📊 **Мониторинг в реальном времени** - Статус, логи, диагностика
- 🧪 **Тестирование сервисов** - Проверка Discord, YouTube, сети
- 📝 **Управление списками** - Редактор доменов и IP адресов
- ⚙️ **Гибкие настройки** - Конфигурация под ваши потребности
- 🔧 **Диагностика** - Автоматическое решение проблем

## 📁 Структура проекта

```
zapret-discord-youtube/
├── gui/                          # 📂 GUI приложение
│   ├── zapret_gui.py            # 🎯 Основное приложение
│   ├── start_gui.pyw            # 🚀 Запуск без консоли
│   ├── setup.py                 # ⚙️ Скрипт настройки
│   ├── install_gui.bat          # 📦 Установщик Windows
│   ├── build_exe.py             # 🔨 Сборка EXE файла
│   ├── requirements.txt         # 📋 Зависимости Python
│   ├── config.json              # ⚙️ Конфигурация
│   ├── utils/                   # 🛠️ Утилиты
│   │   ├── zapret_manager.py    # 🎮 Управление zapret
│   │   ├── autostart.py         # 🚀 Автозапуск Windows
│   │   └── network_test.py      # 🌐 Тестирование сети
│   ├── assets/                  # 🎨 Ресурсы
│   │   └── icon.*               # 🖼️ Иконки приложения
│   └── docs/                    # 📚 Документация
│       ├── README_GUI.md        # 📖 Полная документация
│       └── QUICK_START.md       # 🚀 Быстрый старт
```

## 🚀 Быстрая установка

### Автоматическая установка (рекомендуется)

1. **Скачайте** последний релиз [zapret-discord-youtube](https://github.com/Flowseal/zapret-discord-youtube/releases)
2. **Распакуйте** архив в папку без кириллицы
3. **Перейдите** в папку `gui`
4. **Запустите** `install_gui.bat` **от имени администратора**

```batch
# Автоматически установит Python зависимости
# Создаст ярлык на рабочем столе
# Настроит конфигурацию
```

### Ручная установка

```bash
# Клонируйте репозиторий
git clone https://github.com/Flowseal/zapret-discord-youtube.git
cd zapret-discord-youtube/gui

# Установите зависимости
pip install -r requirements.txt

# Запустите настройку
python setup.py

# Запустите GUI
python zapret_gui.py
```

## 🎮 Использование

### Основной интерфейс

```
┌─────────────────────────────────────────────────────────┐
│ Zapret Discord YouTube GUI v1.0                        │
├─────────────────────────────────────────────────────────┤
│ [Управление] [Списки] [Диагностика] [Настройки]        │
├─────────────────────────────────────────────────────────┤
│ Стратегия: [general.bat ▼]                             │
│ [▶ Запустить] [⏹ Остановить] [🔄 Перезапустить]        │
│                                                         │
│ Статус: ● Запущен                                       │
│ ☑ Запускать при старте Windows                         │
│                                                         │
│ [Тест Discord] [Тест YouTube] [Диагностика]             │
│                                                         │
│ ┌─────────────── Логи ───────────────┐                 │
│ │ [12:34:56] Запуск стратегии...     │                 │
│ │ [12:34:57] Zapret запущен успешно  │                 │
│ │ [12:34:58] Discord: ✅ Доступен    │                 │
│ └────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────┘
```

### Быстрый старт

1. **Выберите стратегию** (например, `general.bat`)
2. **Нажмите "▶ Запустить"**
3. **Проверьте работу** кнопками тестирования
4. **Настройте автозапуск** в настройках

## ⚙️ Автозапуск Windows 11

GUI поддерживает три метода автозапуска:

### 🏆 Task Scheduler (рекомендуется)
- ✅ Максимальная надежность
- ✅ Гибкие настройки времени
- ✅ Поддержка задержки запуска
- ❌ Требует права администратора

### 📝 Реестр Windows
- ✅ Простота настройки
- ✅ Быстрый запуск
- ❌ Может блокироваться антивирусами

### 🛡️ Служба Windows
- ✅ Максимальная стабильность
- ✅ Работа без входа в систему
- ❌ Сложность настройки

## 🧪 Тестирование и диагностика

### Встроенные тесты

- **Discord Test** - Проверка доступности discord.com, discordapp.com
- **YouTube Test** - Проверка доступности youtube.com, youtu.be
- **Network Test** - Ping, DNS, трассировка маршрута
- **Zapret Status** - Статус процессов winws.exe

### Автоматическая диагностика

```python
# Проверяет:
✅ Наличие файлов zapret
✅ Права доступа
✅ Состояние WinDivert
✅ Сетевые настройки
✅ Конфликты с антивирусами
```

## 📊 Мониторинг

### Индикаторы статуса

| Цвет | Статус | Описание |
|------|--------|----------|
| 🟢 | Запущен | Zapret работает нормально |
| 🔴 | Остановлен | Zapret не активен |
| 🟡 | Проблемы | Частичная работоспособность |
| ⚪ | Неизвестно | Статус не определен |

### Системный трей

- **Минимизация в трей** при закрытии окна
- **Уведомления** о смене статуса
- **Быстрые действия** из контекстного меню

## 🛠️ Расширенные возможности

### Создание исполняемого файла

```bash
# Установите PyInstaller
pip install pyinstaller

# Соберите EXE
python build_exe.py

# Результат в папке dist/
dist/ZapretGUI.exe
dist/install.bat
```

### Кастомизация интерфейса

```python
# Темы оформления
themes = ['default', 'clam', 'alt', 'classic']

# Настройка цветов
colors = {
    'success': '#2ecc71',
    'error': '#e74c3c', 
    'warning': '#f39c12',
    'info': '#3498db'
}
```

### Добавление новых стратегий

1. Поместите `.bat` файл в корень zapret
2. Имя должно начинаться с `general`
3. Перезапустите GUI

## 🔧 Конфигурация

### config.json

```json
{
  "last_strategy": "general.bat",
  "auto_start_on_launch": false,
  "minimize_to_tray": true,
  "check_updates": true,
  "autostart_method": "task_scheduler",
  "network_test_timeout": 10,
  "log_level": "INFO"
}
```

### Переменные окружения

```batch
# Путь к zapret (если не автоопределен)
set ZAPRET_PATH=C:\zapret-discord-youtube

# Уровень логирования
set LOG_LEVEL=DEBUG

# Таймаут сетевых операций
set NETWORK_TIMEOUT=15
```

## 🐛 Решение проблем

### Частые ошибки

#### "Python не найден"
```bash
# Установите Python 3.8+
https://www.python.org/downloads/

# Добавьте в PATH при установке
☑ Add Python to PATH
```

#### "Модуль не найден"
```bash
# Переустановите зависимости
pip install -r requirements.txt --force-reinstall

# Проверьте виртуальное окружение
pip list
```

#### "Нет прав доступа"
```bash
# Запустите от имени администратора
Правый клик → "Запуск от имени администратора"

# Или через PowerShell
Start-Process python -ArgumentList "zapret_gui.py" -Verb RunAs
```

#### "Антивирус блокирует"
```bash
# Добавьте исключения для:
- Папка zapret-discord-youtube
- Файл winws.exe
- Файл WinDivert.dll
```

### Логи и отладка

```bash
# Логи находятся в:
gui/logs/gui.log          # Основные логи GUI
gui/logs/zapret.log       # Логи zapret процессов
gui/logs/network.log      # Логи сетевых тестов

# Включение отладки:
python zapret_gui.py --debug
```

## 📚 Документация

- 📖 [Полная документация](gui/README_GUI.md)
- 🚀 [Быстрый старт](gui/QUICK_START.md)
- 🔧 [API документация](gui/docs/API.md)
- 🎯 [Примеры использования](gui/docs/EXAMPLES.md)

## 🤝 Участие в разработке

### Структура кода

```python
zapret_gui.py           # Основной GUI класс
├── ZapretGUI          # Главное окно
├── create_widgets()   # Создание интерфейса
├── start_zapret()     # Запуск стратегий
└── update_status()    # Обновление статуса

utils/
├── zapret_manager.py  # Управление процессами
├── autostart.py       # Автозапуск Windows
└── network_test.py    # Сетевые тесты
```

### Добавление функций

1. **Форкните** репозиторий
2. **Создайте** ветку для новой функции
3. **Добавьте** тесты
4. **Создайте** Pull Request

## 📄 Лицензия

Проект распространяется под лицензией [MIT](../LICENSE.txt).

## 🙏 Благодарности

- **[bol-van](https://github.com/bol-van)** - автор оригинального zapret
- **[Flowseal](https://github.com/Flowseal)** - автор zapret-discord-youtube
- **Сообщество** - тестирование и обратная связь

## 📞 Поддержка

- 🐛 [Issues](https://github.com/Flowseal/zapret-discord-youtube/issues)
- 💬 [Discussions](https://github.com/Flowseal/zapret-discord-youtube/discussions)
- 📧 Email: support@zapret-gui.com

---

<div align="center">

**⭐ Поставьте звезду, если проект оказался полезным!**

[🚀 Скачать](https://github.com/Flowseal/zapret-discord-youtube/releases) • [📖 Документация](gui/README_GUI.md) • [💬 Обсуждения](https://github.com/Flowseal/zapret-discord-youtube/discussions)

</div>
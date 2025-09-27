<div align="center">

# 🎯 Zapret Discord YouTube GUI

**Графический интерфейс для zapret-discord-youtube с поддержкой автозапуска в Windows 11**

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%2011-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![GUI](https://img.shields.io/badge/GUI-tkinter-orange.svg)

Альтернатива https://github.com/bol-van/zapret-win-bundle с современным GUI  
Также вы можете материально поддержать оригинального разработчика zapret [тут](https://github.com/bol-van/zapret?tab=readme-ov-file#%D0%BF%D0%BE%D0%B4%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D1%82%D1%8C-%D1%80%D0%B0%D0%B7%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D1%87%D0%B8%D0%BA%D0%B0)

</div>

## 🆕 Новинка: Графический интерфейс!

🎉 **Теперь с GUI!** Управляйте zapret через удобный графический интерфейс:

- 🖥️ **Современный интерфейс** - Простое управление одним кликом
- 🚀 **Автозапуск Windows 11** - Task Scheduler, реестр, службы
- 📊 **Мониторинг в реальном времени** - Статус, логи, диагностика
- 🧪 **Тестирование сервисов** - Проверка Discord и YouTube
- 📝 **Редактор списков** - Управление доменами и IP
- 🔧 **Автодиагностика** - Решение проблем автоматически

### 🚀 Быстрая установка GUI

```bash
# 1. Перейдите в папку gui
cd gui

# 2. Запустите установщик от имени администратора
install_gui.bat

# 3. Используйте ярлык "Zapret GUI" на рабочем столе
```

📖 **[Полная документация GUI](gui/README_GUI.md)** | 🚀 **[Быстрый старт](gui/QUICK_START.md)**

> [!CAUTION]
>
> ### АНТИВИРУСЫ
> WinDivert может вызвать реакцию антивируса.
> WinDivert - это инструмент для перехвата и фильтрации трафика, необходимый для работы zapret.
> Замена iptables и NFQUEUE в Linux, которых нет под Windows.
> Он может использоваться как хорошими, так и плохими программами, но сам по себе не является вирусом.
> Драйвер WinDivert64.sys подписан для возможности загрузки в 64-битное ядро Windows.
> Но антивирусы склонны относить подобное к классам повышенного риска или хакерским инструментам.
> В случае проблем используйте исключения или выключайте антивирус совсем.
>
> **💡 GUI автоматически диагностирует проблемы с антивирусами и предлагает решения!**
>
> **Выдержка из [`readme.md`](https://github.com/bol-van/zapret-win-bundle/blob/master/readme.md#%D0%B0%D0%BD%D1%82%D0%B8%D0%B2%D0%B8%D1%80%D1%83%D1%81%D1%8B) репозитория [bol-van/zapret-win-bundle](https://github.com/bol-van/zapret-win-bundle)*

> [!IMPORTANT]
> Все бинарные файлы в папке [`bin`](./bin) взяты из [zapret-win-bundle/zapret-winws](https://github.com/bol-van/zapret-win-bundle/tree/master/zapret-winws). Вы можете это проверить с помощью хэшей/контрольных сумм. Проверяйте, что запускаете, используя сборки из интернета!

## ⚙️ Использование

### 🎯 Вариант 1: С графическим интерфейсом (рекомендуется)

1. **Включите Secure DNS** в браузере или Windows 11
   - Chrome: "Использовать безопасный DNS" → выбрать поставщика
   - Firefox: "DNS через HTTPS" → "Максимальная защита"
   - Windows 11: [Настройки DNS](https://www.howtogeek.com/765940/how-to-enable-dns-over-https-on-windows-11/)

2. **Скачайте проект** и распакуйте в папку без кириллицы

3. **Установите GUI**:
   ```bash
   cd gui
   install_gui.bat  # Запустить от имени администратора
   ```

4. **Запустите через ярлык** "Zapret GUI" на рабочем столе

5. **Выберите стратегию** и нажмите "▶ Запустить"

### 🖥️ Вариант 2: Классический (командная строка)

1. Включите Secure DNS (см. выше)
2. Загрузите архив со [страницы релизов](https://github.com/nejdlin10/zapret-discord-youtube-gui/releases/latest)
3. Распакуйте в папку без кириллицы/спец. символов
4. Запустите нужный `.bat` файл от имени администратора

## 📁 Структура проекта

```
zapret-discord-youtube/
├── 🎯 gui/                     # Графический интерфейс
│   ├── zapret_gui.py          # Основное приложение
│   ├── install_gui.bat        # Установщик GUI
│   ├── utils/                 # Утилиты (автозапуск, тесты)
│   └── docs/                  # Документация GUI
├── general*.bat               # Стратегии обхода
├── service.bat                # Служебные функции
├── bin/                       # Исполняемые файлы
└── lists/                     # Списки доменов и IP
```

## ℹ️ Краткие описания файлов

- [**`general.bat ...`**](./general.bat) - запуск со стратегией для обхода блокировок  
  **Работоспособность той или иной стратегии зависит от многих факторов. Пробуйте разные стратегии (ALT, МГТС и другие), пока не найдёте рабочее для вас решение**

- [**`service.bat`**](./service.bat) - вспомогательные скрипты:
  - <ins>**`Install Service`** - установка любой стратегии в автозапуск (services.msc)</ins>
  - **`Remove Services`** - удаление стратегии и WinDivert из служб
  - **`Check Status`** - проверка статуса обхода и служб (стратегии на автозапуске и WinDivert)
  - **`Run Diagnostics`** - диагностика на распространённые причины, по которым zapret может не работать.  
  В конце можно очистить кэш <img src="https://cdn-icons-png.flaticon.com/128/5968/5968756.png" height=11 /> `Discord`, что может помочь, если он неожиданно перестал работать
  - **`Check Updates`** - проверка на обновления
  - **`Switch Game Filter`** - переключение режима обхода для игр (и других сервисов, использующих UDP и TCP на портах выше 1023).  
  **После переключения требуется перезапуск стратегии.**  
  В скобках указан текущий статус (включено/выключено).
  - **`Switch ipset`** - переключение режима обхода сервисов из `ipset-all.txt`.  
  Полезно при тестировании, если не работает то, что не заблокировано.  
  В скобках указан текущий статус (загружен список/пустой список).
  - **`Update ipset list`** - обновление списка `ipset-all.txt` актуальным из репозитория


## ☑️Распространенные проблемы

### После запуска скрипта `general*` ничего не происходит

- После запуска стратегии (отдельным bat файлом, не через service), должен открыться winws.exe (обход), который можно увидеть в панели задач.  
Если этого не произошло, то см. [#522](https://github.com/Flowseal/zapret-discord-youtube/issues/522)

### Обход не работает / перестал работать

> [!IMPORTANT]
> **Стратегии блокировок со временем изменяются.**
> Определенная стратегия обхода zapret может работать какое-то время, но если меняется способ блокировки или обнаружения обхода блокировки, то она перестанет работать.
> В репозитории представлены множество различных стратегий для обхода. Если ни одна из них вам не помогает, то вам необходимо создать новую, взяв за основу одну из представленных здесь и изменив её параметры.
> Информацию про параметры стратегий вы можете найти [тут](https://github.com/bol-van/zapret/blob/master/docs/readme.md#nfqws).

- Проверьте, чтобы не было ошибок в `service.bat` -> `Run Diagnostics`

- Убедитесь, что адрес ресурса записан в списках доменов или IP

- Проверьте другие стратегии (**`ALT`**/**`МГТС`** и другие)

- Выполните полную переустанвоку:
  - `service.bat` -> `Remove Services`
  - `service.bat` -> `Run Diagnostics` (если есть ошибки - устраните их) -> в конце Y
  - Удалите папку с запретом
  - Перезапустите устройство
  - Скачайте последнюю версию [со страницы релизов](https://github.com/Flowseal/zapret-discord-youtube/releases) (`zapret-discord-youtube-...`)
  - Распакуйте в новую папку в корне диска (без спец. символов и пробелов)
  - Далее пробуйте запускать различные `general` скрипты (стратегии). Проверьте доступность интернет ресурсов - если не работают, то закрывайте программу (в панели задач иконка замочка) и пробуйте другую стратегию
  - Как найдёте рабочую стратегию, можете поставить её на автозапуск: `service.bat` -> `Install Service` -> выбираете нужную

- См. [#765](https://github.com/Flowseal/zapret-discord-youtube/issues/765)

### Не работает игра/приложение с включённым запретом

- Проверьте, что в service.bat `Game Filter` **`disabled`**, а `ipset` **`empty`**. Иначе это может затронуть доступность ресурсов, которых вы не ожидали.

### Античит ругается на WinDivert

- Прочитайте инструкцию тут - https://github.com/bol-van/zapret-win-bundle/tree/master/windivert-hide

### Требуется цифровая подпись драйвера WinDivert (Windows 7)

- Замените файлы `WinDivert.dll` и `WinDivert64.sys` в папке [`bin`](./bin) на одноименные из [zapret-win-bundle/win7](https://github.com/bol-van/zapret-win-bundle/tree/master/win7)

### При удалении с помощью [**`service.bat`**](./service.bat), WinDivert остается в службах

1. Узнайте название службы с помощью команды, в командной строке Windows (Win+R, `cmd`):

```cmd
driverquery | find "Divert"
```

2. Остановите и удалите службу командами:

```cmd
sc stop название_из_первого_шага

sc delete название_из_первого_шага
```

### Не работает <img src="https://cdn-icons-png.flaticon.com/128/5968/5968756.png" height=18 /> Discord

- См. [#252](https://github.com/Flowseal/zapret-discord-youtube/discussions/252)

### Не работает <img src="https://cdn-icons-png.flaticon.com/128/1384/1384060.png" height=18 /> YouTube

- См. [#251](https://github.com/Flowseal/zapret-discord-youtube/discussions/251)

### Не нашли своей проблемы

* Создайте её [тут](https://github.com/Flowseal/zapret-discord-youtube/issues)

## 🗒️Добавление адресов прочих заблокированных ресурсов

Список блокирующихся адресов для обхода можно расширить, добавляя их в:
- [`list-general.txt`](./lists/list-general.txt) для доменов (поддомены автоматически учитываются)
- [`ipset-all.txt`](./lists/ipset-all.txt) для IP и подсетей

## 🆕 Что нового в GUI версии

### ✨ Основные возможности GUI
- 🖥️ **Современный интерфейс** - Управление через удобный GUI
- 🚀 **Автозапуск Windows 11** - Task Scheduler, реестр, службы
- 📊 **Мониторинг** - Статус, логи, диагностика в реальном времени
- 🧪 **Тестирование** - Проверка Discord, YouTube, сети
- 📝 **Редактор списков** - Управление доменами и IP адресами
- 🔧 **Автодиагностика** - Решение проблем автоматически
- 📦 **Простая установка** - Автоматический установщик
- 🎨 **Системный трей** - Работа в фоновом режиме

### 🔧 Методы автозапуска
1. **Task Scheduler** (рекомендуется) - Максимальная надежность
2. **Реестр Windows** - Простота настройки
3. **Службы Windows** - Для продвинутых пользователей

### 📖 Документация GUI
- 📚 [Полная документация](gui/README_GUI.md) - Подробное руководство
- 🚀 [Быстрый старт](gui/QUICK_START.md) - 5-минутная установка
- 🔧 [Развертывание в GitHub](DEPLOY_TO_GITHUB.md) - Для разработчиков

## ⭐ Поддержка проекта

Вы можете поддержать проект, поставив :star: этому репозиторию (сверху справа этой страницы)

Также вы можете материально поддержать оригинального разработчика zapret [тут](https://github.com/bol-van/zapret?tab=readme-ov-file#%D0%BF%D0%BE%D0%B4%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D1%82%D1%8C-%D1%80%D0%B0%D0%B7%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D1%87%D0%B8%D0%BA%D0%B0)

<a href="https://star-history.com/#Flowseal/zapret-discord-youtube&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Flowseal/zapret-discord-youtube&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Flowseal/zapret-discord-youtube&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Flowseal/zapret-discord-youtube&type=Date" />
 </picture>
</a>

## ⚖️Лицензирование

Проект распространяется на условиях лицензии [MIT](https://github.com/Flowseal/zapret-discord-youtube/blob/main/LICENSE.txt)

## 🩷Благодарность участникам проекта

[![Contributors](https://contrib.rocks/image?repo=Flowseal/zapret-discord-youtube)](https://github.com/Flowseal/zapret-discord-youtube/graphs/contributors)

💖 Отдельная благодарность:
- **[bol-van](https://github.com/bol-van)** - разработчику оригинального [zapret](https://github.com/bol-van/zapret)
- **[Flowseal](https://github.com/Flowseal)** - автору [zapret-discord-youtube](https://github.com/Flowseal/zapret-discord-youtube)
- **Сообществу** - за тестирование и обратную связь

---

<div align="center">

**🎯 Попробуйте новый GUI - управление zapret стало еще проще!**

[📥 Скачать](https://github.com/nejdlin10/zapret-discord-youtube-gui/releases) • [📖 Документация](gui/README_GUI.md) • [🚀 Быстрый старт](gui/QUICK_START.md)

</div>

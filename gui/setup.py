#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Setup script for Zapret GUI
Скрипт настройки и проверки зависимостей
"""

import sys
import os
import subprocess
import json
from pathlib import Path


def check_python_version():
    """Проверяет версию Python"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Требуется Python 3.8+, найден {version.major}.{version.minor}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Проверяет установленные зависимости"""
    required_packages = [
        'tkinter',
        'requests', 
        'psutil'
    ]
    
    optional_packages = [
        'pillow',
        'pystray'
    ]
    
    if sys.platform == 'win32':
        required_packages.append('pywin32')
    
    missing_required = []
    missing_optional = []
    
    for package in required_packages:
        try:
            if package == 'tkinter':
                import tkinter
            elif package == 'requests':
                import requests
            elif package == 'psutil':
                import psutil
            elif package == 'pywin32':
                import win32api
            
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_required.append(package)
    
    for package in optional_packages:
        try:
            if package == 'pillow':
                import PIL
            elif package == 'pystray':
                import pystray
            
            print(f"✅ {package} (опционально)")
        except ImportError:
            print(f"⚠️  {package} (опционально)")
            missing_optional.append(package)
    
    return missing_required, missing_optional


def install_dependencies(packages):
    """Устанавливает зависимости"""
    if not packages:
        return True
    
    print(f"\n📦 Установка зависимостей: {', '.join(packages)}")
    
    try:
        cmd = [sys.executable, '-m', 'pip', 'install'] + packages
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Зависимости установлены успешно")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка установки: {e}")
        print(f"Вывод: {e.stdout}")
        print(f"Ошибки: {e.stderr}")
        return False


def check_zapret_files():
    """Проверяет наличие файлов zapret"""
    current_dir = Path(__file__).parent
    zapret_dir = current_dir.parent
    
    required_files = [
        'general.bat',
        'service.bat',
        'bin/winws.exe',
        'lists/list-general.txt'
    ]
    
    missing_files = []
    
    print("\n📁 Проверка файлов zapret:")
    for file_path in required_files:
        full_path = zapret_dir / file_path
        if full_path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
            missing_files.append(file_path)
    
    return missing_files


def create_config():
    """Создает конфигурационный файл"""
    config_path = Path(__file__).parent / 'config.json'
    
    if config_path.exists():
        print("✅ Конфигурация уже существует")
        return True
    
    default_config = {
        "last_strategy": "general.bat",
        "auto_start_on_launch": False,
        "minimize_to_tray": True,
        "check_updates": True,
        "theme": "default",
        "zapret_path": str(Path(__file__).parent.parent),
        "autostart_method": "task_scheduler",
        "log_level": "INFO",
        "network_test_timeout": 10,
        "update_check_interval": 86400,
        "window_geometry": "800x600",
        "window_position": "center"
    }
    
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=2, ensure_ascii=False)
        print("✅ Конфигурация создана")
        return True
    except Exception as e:
        print(f"❌ Ошибка создания конфигурации: {e}")
        return False


def create_directories():
    """Создает необходимые папки"""
    current_dir = Path(__file__).parent
    
    directories = [
        'logs',
        'assets',
        'temp'
    ]
    
    for dir_name in directories:
        dir_path = current_dir / dir_name
        if not dir_path.exists():
            try:
                dir_path.mkdir(parents=True, exist_ok=True)
                print(f"✅ Создана папка: {dir_name}")
            except Exception as e:
                print(f"❌ Ошибка создания папки {dir_name}: {e}")
                return False
        else:
            print(f"✅ Папка существует: {dir_name}")
    
    return True


def test_gui():
    """Тестирует запуск GUI"""
    print("\n🧪 Тестирование GUI...")
    
    try:
        # Пытаемся импортировать основные модули
        import tkinter as tk
        print("✅ tkinter доступен")
        
        # Создаем тестовое окно
        root = tk.Tk()
        root.withdraw()  # Скрываем окно
        
        # Проверяем создание виджетов
        test_label = tk.Label(root, text="Test")
        test_button = tk.Button(root, text="Test")
        
        root.destroy()
        print("✅ GUI компоненты работают")
        return True
        
    except Exception as e:
        print(f"❌ Ошибка тестирования GUI: {e}")
        return False


def main():
    """Основная функция настройки"""
    print("🚀 Настройка Zapret Discord YouTube GUI")
    print("=" * 50)
    
    # Проверяем Python
    if not check_python_version():
        return False
    
    # Проверяем зависимости
    print("\n📦 Проверка зависимостей:")
    missing_required, missing_optional = check_dependencies()
    
    # Устанавливаем обязательные зависимости
    if missing_required:
        if not install_dependencies(missing_required):
            print("\n❌ Не удалось установить обязательные зависимости")
            return False
    
    # Предлагаем установить опциональные
    if missing_optional:
        print(f"\n⚠️  Опциональные зависимости не установлены: {', '.join(missing_optional)}")
        response = input("Установить опциональные зависимости? (y/n): ").lower()
        if response in ['y', 'yes', 'да']:
            install_dependencies(missing_optional)
    
    # Проверяем файлы zapret
    missing_zapret = check_zapret_files()
    if missing_zapret:
        print(f"\n⚠️  Отсутствуют файлы zapret: {', '.join(missing_zapret)}")
        print("Убедитесь, что GUI находится в папке gui внутри zapret-discord-youtube")
    
    # Создаем конфигурацию
    print("\n⚙️  Настройка конфигурации:")
    create_config()
    
    # Создаем папки
    print("\n📁 Создание папок:")
    create_directories()
    
    # Тестируем GUI
    if not test_gui():
        return False
    
    print("\n" + "=" * 50)
    print("✅ Настройка завершена успешно!")
    print("\nДля запуска GUI используйте:")
    print("  python zapret_gui.py")
    print("  или")
    print("  python start_gui.pyw  (без консоли)")
    
    # Предлагаем запустить
    response = input("\nЗапустить GUI сейчас? (y/n): ").lower()
    if response in ['y', 'yes', 'да']:
        try:
            from zapret_gui import ZapretGUI
            app = ZapretGUI()
            app.run()
        except Exception as e:
            print(f"❌ Ошибка запуска: {e}")
    
    return True


if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Настройка прервана пользователем")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Неожиданная ошибка: {e}")
        sys.exit(1)
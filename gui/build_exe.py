#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build executable for Zapret GUI
Создание исполняемого файла для Windows
"""

import os
import sys
import subprocess
from pathlib import Path


def check_pyinstaller():
    """Проверяет наличие PyInstaller"""
    try:
        import PyInstaller
        print(f"✅ PyInstaller {PyInstaller.__version__}")
        return True
    except ImportError:
        print("❌ PyInstaller не найден")
        return False


def install_pyinstaller():
    """Устанавливает PyInstaller"""
    print("📦 Установка PyInstaller...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'pyinstaller'], 
                      check=True)
        print("✅ PyInstaller установлен")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка установки PyInstaller: {e}")
        return False


def create_spec_file():
    """Создает spec файл для PyInstaller"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['zapret_gui.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('config.json', '.'),
        ('requirements.txt', '.'),
        ('assets', 'assets'),
        ('utils', 'utils'),
    ],
    hiddenimports=[
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'tkinter.scrolledtext',
        'requests',
        'psutil',
        'win32api',
        'win32con',
        'win32gui',
        'winreg',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='ZapretGUI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Без консоли
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/icon.ico' if os.path.exists('assets/icon.ico') else None,
    version_file='version_info.txt' if os.path.exists('version_info.txt') else None,
)
'''
    
    with open('zapret_gui.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✅ Spec файл создан")


def create_version_info():
    """Создает файл с информацией о версии"""
    version_info = '''# UTF-8
#
# For more details about fixed file info 'ffi' see:
# http://msdn.microsoft.com/en-us/library/ms646997.aspx
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1,0,0,0),
    prodvers=(1,0,0,0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
    ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Zapret Community'),
        StringStruct(u'FileDescription', u'Zapret Discord YouTube GUI'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'ZapretGUI'),
        StringStruct(u'LegalCopyright', u'© 2024 Zapret Community'),
        StringStruct(u'OriginalFilename', u'ZapretGUI.exe'),
        StringStruct(u'ProductName', u'Zapret Discord YouTube GUI'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ]), 
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)
'''
    
    with open('version_info.txt', 'w', encoding='utf-8') as f:
        f.write(version_info)
    
    print("✅ Файл версии создан")


def build_executable():
    """Собирает исполняемый файл"""
    print("🔨 Сборка исполняемого файла...")
    
    try:
        # Запускаем PyInstaller
        cmd = [
            sys.executable, '-m', 'PyInstaller',
            '--clean',
            '--noconfirm',
            'zapret_gui.spec'
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Сборка завершена успешно")
        
        # Проверяем результат
        exe_path = Path('dist/ZapretGUI.exe')
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"✅ Создан файл: {exe_path} ({size_mb:.1f} MB)")
            return True
        else:
            print("❌ Исполняемый файл не найден")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Ошибка сборки: {e}")
        print(f"Вывод: {e.stdout}")
        print(f"Ошибки: {e.stderr}")
        return False


def create_installer_script():
    """Создает скрипт установщика"""
    installer_content = '''@echo off
chcp 65001 > nul
echo ===============================================
echo    Zapret GUI - Установщик исполняемого файла
echo ===============================================
echo.

:: Проверяем наличие исполняемого файла
if not exist "ZapretGUI.exe" (
    echo ОШИБКА: ZapretGUI.exe не найден!
    echo Убедитесь, что файл находится в той же папке
    pause
    exit /b 1
)

:: Создаем папку для программы
set "INSTALL_DIR=%PROGRAMFILES%\\ZapretGUI"
echo Создание папки: %INSTALL_DIR%

mkdir "%INSTALL_DIR%" 2>nul

:: Копируем файлы
echo Копирование файлов...
copy "ZapretGUI.exe" "%INSTALL_DIR%\\" >nul
if exist "config.json" copy "config.json" "%INSTALL_DIR%\\" >nul

:: Создаем ярлык на рабочем столе
echo Создание ярлыка...
set "DESKTOP=%USERPROFILE%\\Desktop"

echo Set oWS = WScript.CreateObject("WScript.Shell") > "%TEMP%\\create_shortcut.vbs"
echo sLinkFile = "%DESKTOP%\\Zapret GUI.lnk" >> "%TEMP%\\create_shortcut.vbs"
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> "%TEMP%\\create_shortcut.vbs"
echo oLink.TargetPath = "%INSTALL_DIR%\\ZapretGUI.exe" >> "%TEMP%\\create_shortcut.vbs"
echo oLink.WorkingDirectory = "%INSTALL_DIR%" >> "%TEMP%\\create_shortcut.vbs"
echo oLink.Description = "Zapret Discord YouTube GUI" >> "%TEMP%\\create_shortcut.vbs"
echo oLink.Save >> "%TEMP%\\create_shortcut.vbs"

cscript //nologo "%TEMP%\\create_shortcut.vbs"
del "%TEMP%\\create_shortcut.vbs"

echo.
echo ===============================================
echo           Установка завершена!
echo ===============================================
echo.
echo Программа установлена в: %INSTALL_DIR%
echo Ярлык создан на рабочем столе
echo.
echo Для запуска используйте ярлык "Zapret GUI"
echo.
pause
'''
    
    with open('dist/install.bat', 'w', encoding='utf-8') as f:
        f.write(installer_content)
    
    print("✅ Установщик создан: dist/install.bat")


def cleanup():
    """Очищает временные файлы"""
    temp_files = [
        'zapret_gui.spec',
        'version_info.txt'
    ]
    
    temp_dirs = [
        'build',
        '__pycache__'
    ]
    
    for file in temp_files:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(f"🗑️  Удален: {file}")
            except:
                pass
    
    import shutil
    for dir_name in temp_dirs:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                print(f"🗑️  Удалена папка: {dir_name}")
            except:
                pass


def main():
    """Основная функция сборки"""
    print("🚀 Сборка исполняемого файла Zapret GUI")
    print("=" * 50)
    
    # Проверяем PyInstaller
    if not check_pyinstaller():
        if not install_pyinstaller():
            return False
    
    # Создаем необходимые файлы
    print("\n📝 Создание конфигурационных файлов:")
    create_spec_file()
    create_version_info()
    
    # Собираем исполняемый файл
    print("\n🔨 Сборка:")
    if not build_executable():
        return False
    
    # Создаем установщик
    print("\n📦 Создание установщика:")
    create_installer_script()
    
    # Очищаем временные файлы
    print("\n🗑️  Очистка:")
    cleanup()
    
    print("\n" + "=" * 50)
    print("✅ Сборка завершена успешно!")
    print("\nФайлы созданы:")
    print("  dist/ZapretGUI.exe - основной исполняемый файл")
    print("  dist/install.bat - установщик")
    print("\nДля распространения используйте папку dist/")
    
    return True


if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Сборка прервана пользователем")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Неожиданная ошибка: {e}")
        sys.exit(1)
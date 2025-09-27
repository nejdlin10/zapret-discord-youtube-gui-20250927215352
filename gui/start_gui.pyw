#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Запуск Zapret GUI без консольного окна
Файл .pyw автоматически запускается pythonw.exe
"""

import sys
import os

# Добавляем текущую папку в путь
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Импортируем и запускаем GUI
try:
    from zapret_gui import ZapretGUI
    
    if __name__ == "__main__":
        app = ZapretGUI()
        app.run()
        
except Exception as e:
    # В случае ошибки показываем сообщение
    import tkinter as tk
    from tkinter import messagebox
    
    root = tk.Tk()
    root.withdraw()  # Скрываем главное окно
    
    messagebox.showerror(
        "Ошибка запуска Zapret GUI",
        f"Не удалось запустить приложение:\n\n{str(e)}\n\n"
        f"Проверьте установку зависимостей:\n"
        f"pip install -r requirements.txt"
    )
    
    root.destroy()
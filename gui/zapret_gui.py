#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zapret Discord YouTube GUI
Графический интерфейс для управления zapret-discord-youtube
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import subprocess
import threading
import os
import sys
import json
import time
import platform
from pathlib import Path
import webbrowser
from datetime import datetime

# Добавляем путь к utils
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

try:
    from utils.zapret_manager import ZapretManager
    from utils.autostart import AutostartManager
    from utils.network_test import NetworkTester
except ImportError:
    # Fallback если модули не найдены
    print("Warning: Utils modules not found, using basic functionality")
    ZapretManager = None
    AutostartManager = None
    NetworkTester = None


class ZapretGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Zapret Discord YouTube GUI v1.0")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)
        
        # Определяем путь к zapret
        self.zapret_path = self.find_zapret_path()
        
        # Инициализируем менеджеры
        self.zapret_manager = ZapretManager(self.zapret_path) if ZapretManager else None
        self.autostart_manager = AutostartManager() if AutostartManager else None
        self.network_tester = NetworkTester() if NetworkTester else None
        
        # Переменные состояния
        self.is_running = False
        self.current_strategy = tk.StringVar()
        self.auto_start_enabled = tk.BooleanVar()
        self.current_process = None
        
        # Загружаем конфигурацию
        self.config = self.load_config()
        
        # Создаем интерфейс
        self.create_widgets()
        self.setup_menu()
        self.update_status()
        
        # Настраиваем обработчики событий
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Автозапуск если включен
        if self.config.get('auto_start_on_launch', False):
            self.root.after(1000, self.auto_start_strategy)

    def find_zapret_path(self):
        """Находит путь к zapret"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(current_dir)
        
        # Проверяем наличие основных файлов zapret
        if os.path.exists(os.path.join(parent_dir, 'general.bat')):
            return parent_dir
        
        # Если не найден, просим пользователя выбрать
        return None

    def load_config(self):
        """Загружает конфигурацию"""
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        default_config = {
            'last_strategy': 'general.bat',
            'auto_start_on_launch': False,
            'minimize_to_tray': True,
            'check_updates': True,
            'theme': 'default'
        }
        
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Объединяем с дефолтными настройками
                    default_config.update(config)
            return default_config
        except Exception as e:
            print(f"Error loading config: {e}")
            return default_config

    def save_config(self):
        """Сохраняет конфигурацию"""
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        try:
            self.config['last_strategy'] = self.current_strategy.get()
            self.config['auto_start_on_launch'] = self.auto_start_enabled.get()
            
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving config: {e}")

    def create_widgets(self):
        """Создает виджеты интерфейса"""
        # Создаем notebook для вкладок
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка "Управление"
        self.create_control_tab()
        
        # Вкладка "Списки"
        self.create_lists_tab()
        
        # Вкладка "Диагностика"
        self.create_diagnostics_tab()
        
        # Вкладка "Настройки"
        self.create_settings_tab()
        
        # Статусная строка
        self.create_status_bar()

    def create_control_tab(self):
        """Создает вкладку управления"""
        control_frame = ttk.Frame(self.notebook)
        self.notebook.add(control_frame, text="Управление")
        
        # Фрейм выбора стратегии
        strategy_frame = ttk.LabelFrame(control_frame, text="Выбор стратегии", padding=10)
        strategy_frame.pack(fill='x', padx=10, pady=5)
        
        # Список стратегий
        strategies = self.get_available_strategies()
        self.current_strategy.set(self.config.get('last_strategy', 'general.bat'))
        
        ttk.Label(strategy_frame, text="Стратегия:").pack(anchor='w')
        strategy_combo = ttk.Combobox(strategy_frame, textvariable=self.current_strategy, 
                                    values=strategies, state='readonly', width=50)
        strategy_combo.pack(fill='x', pady=5)
        
        # Кнопки управления
        buttons_frame = ttk.Frame(strategy_frame)
        buttons_frame.pack(fill='x', pady=5)
        
        self.start_button = ttk.Button(buttons_frame, text="▶ Запустить", 
                                     command=self.start_zapret, style='Accent.TButton')
        self.start_button.pack(side='left', padx=(0, 5))
        
        self.stop_button = ttk.Button(buttons_frame, text="⏹ Остановить", 
                                    command=self.stop_zapret, state='disabled')
        self.stop_button.pack(side='left', padx=5)
        
        self.restart_button = ttk.Button(buttons_frame, text="🔄 Перезапустить", 
                                       command=self.restart_zapret, state='disabled')
        self.restart_button.pack(side='left', padx=5)
        
        # Индикатор статуса
        status_frame = ttk.LabelFrame(control_frame, text="Статус", padding=10)
        status_frame.pack(fill='x', padx=10, pady=5)
        
        self.status_label = ttk.Label(status_frame, text="● Остановлен", foreground='red')
        self.status_label.pack(anchor='w')
        
        # Автозапуск
        autostart_frame = ttk.LabelFrame(control_frame, text="Автозапуск", padding=10)
        autostart_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Checkbutton(autostart_frame, text="Запускать при старте Windows", 
                       variable=self.auto_start_enabled, 
                       command=self.toggle_autostart).pack(anchor='w')
        
        # Тестирование сети
        test_frame = ttk.LabelFrame(control_frame, text="Тестирование", padding=10)
        test_frame.pack(fill='x', padx=10, pady=5)
        
        test_buttons_frame = ttk.Frame(test_frame)
        test_buttons_frame.pack(fill='x')
        
        ttk.Button(test_buttons_frame, text="Тест Discord", 
                  command=lambda: self.test_service('discord')).pack(side='left', padx=(0, 5))
        ttk.Button(test_buttons_frame, text="Тест YouTube", 
                  command=lambda: self.test_service('youtube')).pack(side='left', padx=5)
        ttk.Button(test_buttons_frame, text="Диагностика", 
                  command=self.run_diagnostics).pack(side='left', padx=5)
        
        # Логи
        logs_frame = ttk.LabelFrame(control_frame, text="Логи", padding=10)
        logs_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(logs_frame, height=8, wrap='word')
        self.log_text.pack(fill='both', expand=True)

    def create_lists_tab(self):
        """Создает вкладку управления списками"""
        lists_frame = ttk.Frame(self.notebook)
        self.notebook.add(lists_frame, text="Списки доменов")
        
        # Панель инструментов
        toolbar_frame = ttk.Frame(lists_frame)
        toolbar_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(toolbar_frame, text="Сохранить", 
                  command=self.save_lists).pack(side='left', padx=(0, 5))
        ttk.Button(toolbar_frame, text="Обновить", 
                  command=self.reload_lists).pack(side='left', padx=5)
        ttk.Button(toolbar_frame, text="Экспорт", 
                  command=self.export_lists).pack(side='left', padx=5)
        ttk.Button(toolbar_frame, text="Импорт", 
                  command=self.import_lists).pack(side='left', padx=5)
        
        # Notebook для списков
        lists_notebook = ttk.Notebook(lists_frame)
        lists_notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Список доменов
        domains_frame = ttk.Frame(lists_notebook)
        lists_notebook.add(domains_frame, text="Домены (list-general.txt)")
        
        ttk.Label(domains_frame, text="Список доменов для обхода:").pack(anchor='w', pady=5)
        self.domains_text = scrolledtext.ScrolledText(domains_frame, wrap='word')
        self.domains_text.pack(fill='both', expand=True)
        
        # Список IP
        ip_frame = ttk.Frame(lists_notebook)
        lists_notebook.add(ip_frame, text="IP адреса (ipset-all.txt)")
        
        ttk.Label(ip_frame, text="Список IP адресов и подсетей:").pack(anchor='w', pady=5)
        self.ip_text = scrolledtext.ScrolledText(ip_frame, wrap='word')
        self.ip_text.pack(fill='both', expand=True)
        
        # Загружаем списки
        self.reload_lists()

    def create_diagnostics_tab(self):
        """Создает вкладку диагностики"""
        diag_frame = ttk.Frame(self.notebook)
        self.notebook.add(diag_frame, text="Диагностика")
        
        # Кнопки диагностики
        buttons_frame = ttk.Frame(diag_frame)
        buttons_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(buttons_frame, text="Проверить статус", 
                  command=self.check_status).pack(side='left', padx=(0, 5))
        ttk.Button(buttons_frame, text="Проверить обновления", 
                  command=self.check_updates).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="Очистить кэш Discord", 
                  command=self.clear_discord_cache).pack(side='left', padx=5)
        
        # Результаты диагностики
        self.diag_text = scrolledtext.ScrolledText(diag_frame, wrap='word')
        self.diag_text.pack(fill='both', expand=True, padx=10, pady=5)

    def create_settings_tab(self):
        """Создает вкладку настроек"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Настройки")
        
        # Общие настройки
        general_frame = ttk.LabelFrame(settings_frame, text="Общие настройки", padding=10)
        general_frame.pack(fill='x', padx=10, pady=5)
        
        # Путь к zapret
        path_frame = ttk.Frame(general_frame)
        path_frame.pack(fill='x', pady=5)
        
        ttk.Label(path_frame, text="Путь к zapret:").pack(anchor='w')
        path_entry_frame = ttk.Frame(path_frame)
        path_entry_frame.pack(fill='x', pady=2)
        
        self.path_var = tk.StringVar(value=self.zapret_path or "")
        ttk.Entry(path_entry_frame, textvariable=self.path_var, state='readonly').pack(side='left', fill='x', expand=True)
        ttk.Button(path_entry_frame, text="Обзор...", 
                  command=self.browse_zapret_path).pack(side='right', padx=(5, 0))
        
        # Автозапуск приложения
        ttk.Checkbutton(general_frame, text="Запускать GUI при старте Windows", 
                       variable=tk.BooleanVar()).pack(anchor='w', pady=2)
        
        # Настройки уведомлений
        notif_frame = ttk.LabelFrame(settings_frame, text="Уведомления", padding=10)
        notif_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Checkbutton(notif_frame, text="Показывать уведомления в трее", 
                       variable=tk.BooleanVar()).pack(anchor='w')
        ttk.Checkbutton(notif_frame, text="Проверять обновления при запуске", 
                       variable=tk.BooleanVar()).pack(anchor='w')
        
        # Кнопки
        buttons_frame = ttk.Frame(settings_frame)
        buttons_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Button(buttons_frame, text="Сохранить настройки", 
                  command=self.save_config).pack(side='right', padx=(5, 0))
        ttk.Button(buttons_frame, text="Сброс настроек", 
                  command=self.reset_settings).pack(side='right')

    def create_status_bar(self):
        """Создает статусную строку"""
        self.status_bar = ttk.Frame(self.root)
        self.status_bar.pack(fill='x', side='bottom')
        
        self.status_text = ttk.Label(self.status_bar, text="Готов")
        self.status_text.pack(side='left', padx=5)
        
        # Индикатор версии
        version_label = ttk.Label(self.status_bar, text="v1.0")
        version_label.pack(side='right', padx=5)

    def setup_menu(self):
        """Создает меню"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Меню "Файл"
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Файл", menu=file_menu)
        file_menu.add_command(label="Экспорт конфигурации", command=self.export_config)
        file_menu.add_command(label="Импорт конфигурации", command=self.import_config)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.on_closing)
        
        # Меню "Инструменты"
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Инструменты", menu=tools_menu)
        tools_menu.add_command(label="Открыть папку zapret", command=self.open_zapret_folder)
        tools_menu.add_command(label="Открыть логи", command=self.open_logs_folder)
        
        # Меню "Справка"
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Справка", menu=help_menu)
        help_menu.add_command(label="Документация", command=self.open_docs)
        help_menu.add_command(label="GitHub", command=self.open_github)
        help_menu.add_separator()
        help_menu.add_command(label="О программе", command=self.show_about)

    def get_available_strategies(self):
        """Получает список доступных стратегий"""
        if not self.zapret_path:
            return ['general.bat']
        
        strategies = []
        for file in os.listdir(self.zapret_path):
            if file.startswith('general') and file.endswith('.bat'):
                strategies.append(file)
        
        return sorted(strategies) if strategies else ['general.bat']

    def start_zapret(self):
        """Запускает zapret"""
        if not self.zapret_path:
            messagebox.showerror("Ошибка", "Путь к zapret не найден!")
            return
        
        strategy = self.current_strategy.get()
        if not strategy:
            messagebox.showerror("Ошибка", "Выберите стратегию!")
            return
        
        self.log_message(f"Запуск стратегии: {strategy}")
        
        try:
            # Запускаем в отдельном потоке
            threading.Thread(target=self._run_strategy, args=(strategy,), daemon=True).start()
            
            # Обновляем интерфейс
            self.is_running = True
            self.start_button.config(state='disabled')
            self.stop_button.config(state='normal')
            self.restart_button.config(state='normal')
            self.status_label.config(text="● Запущен", foreground='green')
            
        except Exception as e:
            self.log_message(f"Ошибка запуска: {e}")
            messagebox.showerror("Ошибка", f"Не удалось запустить zapret: {e}")

    def _run_strategy(self, strategy):
        """Выполняет стратегию в отдельном потоке"""
        try:
            strategy_path = os.path.join(self.zapret_path, strategy)
            
            if platform.system() == "Windows":
                # Для Windows
                self.current_process = subprocess.Popen(
                    strategy_path,
                    cwd=self.zapret_path,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
            else:
                # Для других ОС (эмуляция)
                self.log_message("Эмуляция запуска на не-Windows системе")
                time.sleep(2)
                return
            
            # Читаем вывод
            for line in iter(self.current_process.stdout.readline, ''):
                if line:
                    self.root.after(0, lambda l=line: self.log_message(l.strip()))
            
        except Exception as e:
            self.root.after(0, lambda: self.log_message(f"Ошибка выполнения: {e}"))

    def stop_zapret(self):
        """Останавливает zapret"""
        self.log_message("Остановка zapret...")
        
        try:
            if self.current_process:
                self.current_process.terminate()
                self.current_process = None
            
            # Дополнительно убиваем процессы winws.exe
            if platform.system() == "Windows":
                subprocess.run(['taskkill', '/F', '/IM', 'winws.exe'], 
                             capture_output=True, text=True)
            
            # Обновляем интерфейс
            self.is_running = False
            self.start_button.config(state='normal')
            self.stop_button.config(state='disabled')
            self.restart_button.config(state='disabled')
            self.status_label.config(text="● Остановлен", foreground='red')
            
            self.log_message("Zapret остановлен")
            
        except Exception as e:
            self.log_message(f"Ошибка остановки: {e}")

    def restart_zapret(self):
        """Перезапускает zapret"""
        self.stop_zapret()
        time.sleep(1)
        self.start_zapret()

    def toggle_autostart(self):
        """Переключает автозапуск"""
        if not self.autostart_manager:
            messagebox.showwarning("Предупреждение", "Функция автозапуска недоступна")
            return
        
        try:
            if self.auto_start_enabled.get():
                self.autostart_manager.enable_autostart(self.current_strategy.get())
                self.log_message("Автозапуск включен")
            else:
                self.autostart_manager.disable_autostart()
                self.log_message("Автозапуск отключен")
        except Exception as e:
            self.log_message(f"Ошибка настройки автозапуска: {e}")
            messagebox.showerror("Ошибка", f"Не удалось настроить автозапуск: {e}")

    def test_service(self, service):
        """Тестирует доступность сервиса"""
        if not self.network_tester:
            messagebox.showinfo("Информация", "Функция тестирования недоступна")
            return
        
        self.log_message(f"Тестирование {service}...")
        
        def test_thread():
            try:
                result = self.network_tester.test_service(service)
                self.root.after(0, lambda: self.log_message(f"Результат теста {service}: {result}"))
            except Exception as e:
                self.root.after(0, lambda: self.log_message(f"Ошибка теста {service}: {e}"))
        
        threading.Thread(target=test_thread, daemon=True).start()

    def run_diagnostics(self):
        """Запускает диагностику"""
        self.log_message("Запуск диагностики...")
        
        def diag_thread():
            try:
                if self.zapret_path and os.path.exists(os.path.join(self.zapret_path, 'service.bat')):
                    # Запускаем service.bat с параметром диагностики
                    result = subprocess.run(
                        [os.path.join(self.zapret_path, 'service.bat'), 'diagnostics'],
                        cwd=self.zapret_path,
                        capture_output=True,
                        text=True
                    )
                    output = result.stdout + result.stderr
                else:
                    output = "Файл service.bat не найден"
                
                self.root.after(0, lambda: self.show_diagnostics_result(output))
            except Exception as e:
                self.root.after(0, lambda: self.log_message(f"Ошибка диагностики: {e}"))
        
        threading.Thread(target=diag_thread, daemon=True).start()

    def show_diagnostics_result(self, output):
        """Показывает результат диагностики"""
        self.diag_text.delete(1.0, tk.END)
        self.diag_text.insert(tk.END, output)
        self.notebook.select(2)  # Переключаемся на вкладку диагностики

    def save_lists(self):
        """Сохраняет списки доменов и IP"""
        if not self.zapret_path:
            messagebox.showerror("Ошибка", "Путь к zapret не найден!")
            return
        
        try:
            # Сохраняем список доменов
            domains_path = os.path.join(self.zapret_path, 'lists', 'list-general.txt')
            with open(domains_path, 'w', encoding='utf-8') as f:
                f.write(self.domains_text.get(1.0, tk.END))
            
            # Сохраняем список IP
            ip_path = os.path.join(self.zapret_path, 'lists', 'ipset-all.txt')
            with open(ip_path, 'w', encoding='utf-8') as f:
                f.write(self.ip_text.get(1.0, tk.END))
            
            self.log_message("Списки сохранены")
            messagebox.showinfo("Успех", "Списки успешно сохранены!")
            
        except Exception as e:
            self.log_message(f"Ошибка сохранения списков: {e}")
            messagebox.showerror("Ошибка", f"Не удалось сохранить списки: {e}")

    def reload_lists(self):
        """Перезагружает списки"""
        if not self.zapret_path:
            return
        
        try:
            # Загружаем список доменов
            domains_path = os.path.join(self.zapret_path, 'lists', 'list-general.txt')
            if os.path.exists(domains_path):
                with open(domains_path, 'r', encoding='utf-8') as f:
                    self.domains_text.delete(1.0, tk.END)
                    self.domains_text.insert(1.0, f.read())
            
            # Загружаем список IP
            ip_path = os.path.join(self.zapret_path, 'lists', 'ipset-all.txt')
            if os.path.exists(ip_path):
                with open(ip_path, 'r', encoding='utf-8') as f:
                    self.ip_text.delete(1.0, tk.END)
                    self.ip_text.insert(1.0, f.read())
            
        except Exception as e:
            self.log_message(f"Ошибка загрузки списков: {e}")

    def export_lists(self):
        """Экспортирует списки"""
        filename = filedialog.asksaveasfilename(
            title="Экспорт списков",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                data = {
                    'domains': self.domains_text.get(1.0, tk.END),
                    'ip_addresses': self.ip_text.get(1.0, tk.END),
                    'export_date': datetime.now().isoformat()
                }
                
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                
                messagebox.showinfo("Успех", "Списки экспортированы!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка экспорта: {e}")

    def import_lists(self):
        """Импортирует списки"""
        filename = filedialog.askopenfilename(
            title="Импорт списков",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                if 'domains' in data:
                    self.domains_text.delete(1.0, tk.END)
                    self.domains_text.insert(1.0, data['domains'])
                
                if 'ip_addresses' in data:
                    self.ip_text.delete(1.0, tk.END)
                    self.ip_text.insert(1.0, data['ip_addresses'])
                
                messagebox.showinfo("Успех", "Списки импортированы!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка импорта: {e}")

    def check_status(self):
        """Проверяет статус zapret"""
        self.log_message("Проверка статуса...")
        # Здесь можно добавить логику проверки статуса

    def check_updates(self):
        """Проверяет обновления"""
        self.log_message("Проверка обновлений...")
        # Здесь можно добавить логику проверки обновлений

    def clear_discord_cache(self):
        """Очищает кэш Discord"""
        if messagebox.askyesno("Подтверждение", "Очистить кэш Discord?"):
            self.log_message("Очистка кэша Discord...")
            # Здесь можно добавить логику очистки кэша

    def browse_zapret_path(self):
        """Выбор пути к zapret"""
        path = filedialog.askdirectory(title="Выберите папку с zapret")
        if path:
            self.zapret_path = path
            self.path_var.set(path)
            self.save_config()

    def reset_settings(self):
        """Сброс настроек"""
        if messagebox.askyesno("Подтверждение", "Сбросить все настройки?"):
            self.config = {}
            self.save_config()
            messagebox.showinfo("Успех", "Настройки сброшены!")

    def export_config(self):
        """Экспорт конфигурации"""
        filename = filedialog.asksaveasfilename(
            title="Экспорт конфигурации",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")]
        )
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.config, f, indent=2, ensure_ascii=False)
                messagebox.showinfo("Успех", "Конфигурация экспортирована!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка экспорта: {e}")

    def import_config(self):
        """Импорт конфигурации"""
        filename = filedialog.askopenfilename(
            title="Импорт конфигурации",
            filetypes=[("JSON files", "*.json")]
        )
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
                self.save_config()
                messagebox.showinfo("Успех", "Конфигурация импортирована! Перезапустите приложение.")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка импорта: {e}")

    def open_zapret_folder(self):
        """Открывает папку zapret"""
        if self.zapret_path and os.path.exists(self.zapret_path):
            if platform.system() == "Windows":
                os.startfile(self.zapret_path)
            else:
                webbrowser.open(f"file://{self.zapret_path}")

    def open_logs_folder(self):
        """Открывает папку с логами"""
        logs_path = os.path.join(os.path.dirname(__file__), 'logs')
        if not os.path.exists(logs_path):
            os.makedirs(logs_path)
        
        if platform.system() == "Windows":
            os.startfile(logs_path)
        else:
            webbrowser.open(f"file://{logs_path}")

    def open_docs(self):
        """Открывает документацию"""
        webbrowser.open("https://github.com/Flowseal/zapret-discord-youtube")

    def open_github(self):
        """Открывает GitHub"""
        webbrowser.open("https://github.com/Flowseal/zapret-discord-youtube")

    def show_about(self):
        """Показывает информацию о программе"""
        about_text = """
Zapret Discord YouTube GUI v1.0

Графический интерфейс для управления zapret-discord-youtube

Разработано для упрощения использования zapret
на Windows 11 с поддержкой автозапуска.

© 2024
        """
        messagebox.showinfo("О программе", about_text)

    def auto_start_strategy(self):
        """Автозапуск стратегии при старте приложения"""
        if self.config.get('auto_start_on_launch', False):
            self.start_zapret()

    def update_status(self):
        """Обновляет статус приложения"""
        # Здесь можно добавить логику обновления статуса
        self.root.after(5000, self.update_status)  # Обновляем каждые 5 секунд

    def log_message(self, message):
        """Добавляет сообщение в лог"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        
        # Ограничиваем размер лога
        lines = self.log_text.get(1.0, tk.END).split('\n')
        if len(lines) > 1000:
            self.log_text.delete(1.0, f"{len(lines)-500}.0")

    def on_closing(self):
        """Обработчик закрытия приложения"""
        if self.is_running:
            if messagebox.askyesno("Подтверждение", "Zapret запущен. Остановить и выйти?"):
                self.stop_zapret()
                self.save_config()
                self.root.destroy()
        else:
            self.save_config()
            self.root.destroy()

    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = ZapretGUI()
    app.run()
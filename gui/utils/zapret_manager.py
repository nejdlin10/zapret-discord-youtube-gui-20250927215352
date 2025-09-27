#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zapret Manager
Модуль для управления процессами zapret
"""

import subprocess
import os
import platform
import psutil
import time
from typing import List, Optional, Dict


class ZapretManager:
    """Менеджер для управления zapret процессами"""
    
    def __init__(self, zapret_path: str):
        self.zapret_path = zapret_path
        self.current_process = None
        self.is_windows = platform.system() == "Windows"
    
    def get_available_strategies(self) -> List[str]:
        """Получает список доступных стратегий"""
        if not os.path.exists(self.zapret_path):
            return []
        
        strategies = []
        for file in os.listdir(self.zapret_path):
            if file.startswith('general') and file.endswith('.bat'):
                strategies.append(file)
        
        return sorted(strategies)
    
    def is_running(self) -> bool:
        """Проверяет, запущен ли zapret"""
        if not self.is_windows:
            return False
        
        try:
            # Ищем процессы winws.exe
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'] and 'winws.exe' in proc.info['name'].lower():
                    return True
            return False
        except Exception:
            return False
    
    def get_running_processes(self) -> List[Dict]:
        """Получает список запущенных процессов zapret"""
        processes = []
        
        if not self.is_windows:
            return processes
        
        try:
            for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'create_time']):
                if proc.info['name'] and 'winws.exe' in proc.info['name'].lower():
                    processes.append({
                        'pid': proc.info['pid'],
                        'name': proc.info['name'],
                        'cmdline': ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else '',
                        'start_time': proc.info['create_time']
                    })
        except Exception as e:
            print(f"Error getting processes: {e}")
        
        return processes
    
    def start_strategy(self, strategy: str, callback=None) -> bool:
        """Запускает стратегию"""
        if not os.path.exists(self.zapret_path):
            raise FileNotFoundError(f"Zapret path not found: {self.zapret_path}")
        
        strategy_path = os.path.join(self.zapret_path, strategy)
        if not os.path.exists(strategy_path):
            raise FileNotFoundError(f"Strategy not found: {strategy}")
        
        try:
            if self.is_windows:
                # Запускаем bat файл
                self.current_process = subprocess.Popen(
                    strategy_path,
                    cwd=self.zapret_path,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
                
                # Если есть callback, запускаем мониторинг вывода
                if callback:
                    self._monitor_output(callback)
                
                return True
            else:
                # Для не-Windows систем - эмуляция
                if callback:
                    callback(f"Эмуляция запуска стратегии: {strategy}")
                return True
                
        except Exception as e:
            raise RuntimeError(f"Failed to start strategy: {e}")
    
    def stop_all(self) -> bool:
        """Останавливает все процессы zapret"""
        try:
            if self.current_process:
                self.current_process.terminate()
                self.current_process = None
            
            if self.is_windows:
                # Убиваем все процессы winws.exe
                subprocess.run(
                    ['taskkill', '/F', '/IM', 'winws.exe'],
                    capture_output=True,
                    text=True
                )
            
            return True
        except Exception as e:
            print(f"Error stopping processes: {e}")
            return False
    
    def restart_strategy(self, strategy: str, callback=None) -> bool:
        """Перезапускает стратегию"""
        self.stop_all()
        time.sleep(2)  # Ждем завершения процессов
        return self.start_strategy(strategy, callback)
    
    def get_status(self) -> Dict:
        """Получает статус zapret"""
        status = {
            'running': self.is_running(),
            'processes': self.get_running_processes(),
            'zapret_path': self.zapret_path,
            'strategies': self.get_available_strategies()
        }
        
        return status
    
    def run_service_command(self, command: str) -> str:
        """Выполняет команду service.bat"""
        if not self.is_windows:
            return "Service commands not supported on this platform"
        
        service_path = os.path.join(self.zapret_path, 'service.bat')
        if not os.path.exists(service_path):
            return "service.bat not found"
        
        try:
            result = subprocess.run(
                [service_path, command],
                cwd=self.zapret_path,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            return result.stdout + result.stderr
        except subprocess.TimeoutExpired:
            return "Command timed out"
        except Exception as e:
            return f"Error running command: {e}"
    
    def check_dependencies(self) -> Dict:
        """Проверяет зависимости zapret"""
        dependencies = {
            'windivert': False,
            'bin_folder': False,
            'lists_folder': False,
            'service_bat': False
        }
        
        if not os.path.exists(self.zapret_path):
            return dependencies
        
        # Проверяем папку bin
        bin_path = os.path.join(self.zapret_path, 'bin')
        dependencies['bin_folder'] = os.path.exists(bin_path)
        
        # Проверяем WinDivert
        if dependencies['bin_folder']:
            windivert_dll = os.path.join(bin_path, 'WinDivert.dll')
            windivert_sys = os.path.join(bin_path, 'WinDivert64.sys')
            dependencies['windivert'] = os.path.exists(windivert_dll) and os.path.exists(windivert_sys)
        
        # Проверяем папку lists
        lists_path = os.path.join(self.zapret_path, 'lists')
        dependencies['lists_folder'] = os.path.exists(lists_path)
        
        # Проверяем service.bat
        service_path = os.path.join(self.zapret_path, 'service.bat')
        dependencies['service_bat'] = os.path.exists(service_path)
        
        return dependencies
    
    def _monitor_output(self, callback):
        """Мониторит вывод процесса"""
        def monitor():
            if self.current_process:
                try:
                    for line in iter(self.current_process.stdout.readline, ''):
                        if line:
                            callback(line.strip())
                        if self.current_process.poll() is not None:
                            break
                except Exception as e:
                    callback(f"Error monitoring output: {e}")
        
        import threading
        threading.Thread(target=monitor, daemon=True).start()
    
    def get_logs(self) -> List[str]:
        """Получает логи zapret"""
        logs = []
        
        # Здесь можно добавить чтение логов из файлов
        # Пока возвращаем пустой список
        
        return logs
    
    def validate_strategy(self, strategy: str) -> bool:
        """Проверяет валидность стратегии"""
        if not strategy or not strategy.endswith('.bat'):
            return False
        
        strategy_path = os.path.join(self.zapret_path, strategy)
        return os.path.exists(strategy_path)
    
    def get_strategy_info(self, strategy: str) -> Dict:
        """Получает информацию о стратегии"""
        info = {
            'name': strategy,
            'path': os.path.join(self.zapret_path, strategy),
            'exists': False,
            'size': 0,
            'modified': None
        }
        
        if os.path.exists(info['path']):
            info['exists'] = True
            stat = os.stat(info['path'])
            info['size'] = stat.st_size
            info['modified'] = stat.st_mtime
        
        return info
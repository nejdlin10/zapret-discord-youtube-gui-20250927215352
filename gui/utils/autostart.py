#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Autostart Manager
Модуль для управления автозапуском в Windows 11
"""

import subprocess
import os
import platform
import winreg
from typing import Optional, Dict


class AutostartManager:
    """Менеджер автозапуска для Windows 11"""
    
    def __init__(self):
        self.is_windows = platform.system() == "Windows"
        self.task_name = "ZapretDiscordYoutube"
        self.service_name = "ZapretService"
    
    def is_supported(self) -> bool:
        """Проверяет поддержку автозапуска"""
        return self.is_windows
    
    def enable_autostart(self, strategy: str, zapret_path: str, method: str = "task_scheduler") -> bool:
        """Включает автозапуск"""
        if not self.is_windows:
            raise RuntimeError("Autostart is only supported on Windows")
        
        if method == "task_scheduler":
            return self._enable_task_scheduler(strategy, zapret_path)
        elif method == "registry":
            return self._enable_registry(strategy, zapret_path)
        elif method == "service":
            return self._enable_service(strategy, zapret_path)
        else:
            raise ValueError(f"Unknown autostart method: {method}")
    
    def disable_autostart(self, method: str = "all") -> bool:
        """Отключает автозапуск"""
        if not self.is_windows:
            return True
        
        success = True
        
        if method in ["all", "task_scheduler"]:
            success &= self._disable_task_scheduler()
        
        if method in ["all", "registry"]:
            success &= self._disable_registry()
        
        if method in ["all", "service"]:
            success &= self._disable_service()
        
        return success
    
    def get_autostart_status(self) -> Dict:
        """Получает статус автозапуска"""
        status = {
            'task_scheduler': False,
            'registry': False,
            'service': False,
            'supported': self.is_windows
        }
        
        if not self.is_windows:
            return status
        
        status['task_scheduler'] = self._check_task_scheduler()
        status['registry'] = self._check_registry()
        status['service'] = self._check_service()
        
        return status
    
    def _enable_task_scheduler(self, strategy: str, zapret_path: str) -> bool:
        """Включает автозапуск через Task Scheduler"""
        try:
            strategy_path = os.path.join(zapret_path, strategy)
            
            # XML конфигурация задачи
            task_xml = f'''<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Date>2024-01-01T00:00:00</Date>
    <Author>Zapret GUI</Author>
    <Description>Автозапуск Zapret Discord YouTube</Description>
  </RegistrationInfo>
  <Triggers>
    <LogonTrigger>
      <Enabled>true</Enabled>
      <Delay>PT30S</Delay>
    </LogonTrigger>
  </Triggers>
  <Principals>
    <Principal id="Author">
      <LogonType>InteractiveToken</LogonType>
      <RunLevel>HighestAvailable</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowHardTerminate>true</AllowHardTerminate>
    <StartWhenAvailable>true</StartWhenAvailable>
    <RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable>
    <IdleSettings>
      <StopOnIdleEnd>false</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <Enabled>true</Enabled>
    <Hidden>false</Hidden>
    <RunOnlyIfIdle>false</RunOnlyIfIdle>
    <WakeToRun>false</WakeToRun>
    <ExecutionTimeLimit>PT0S</ExecutionTimeLimit>
    <Priority>7</Priority>
  </Settings>
  <Actions Context="Author">
    <Exec>
      <Command>{strategy_path}</Command>
      <WorkingDirectory>{zapret_path}</WorkingDirectory>
    </Exec>
  </Actions>
</Task>'''
            
            # Создаем временный файл с XML
            import tempfile
            with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False, encoding='utf-16') as f:
                f.write(task_xml)
                xml_path = f.name
            
            try:
                # Создаем задачу
                result = subprocess.run([
                    'schtasks', '/create',
                    '/tn', self.task_name,
                    '/xml', xml_path,
                    '/f'  # Перезаписать если существует
                ], capture_output=True, text=True)
                
                return result.returncode == 0
            finally:
                # Удаляем временный файл
                try:
                    os.unlink(xml_path)
                except:
                    pass
                    
        except Exception as e:
            print(f"Error enabling task scheduler autostart: {e}")
            return False
    
    def _disable_task_scheduler(self) -> bool:
        """Отключает автозапуск через Task Scheduler"""
        try:
            result = subprocess.run([
                'schtasks', '/delete',
                '/tn', self.task_name,
                '/f'
            ], capture_output=True, text=True)
            
            return result.returncode == 0
        except Exception as e:
            print(f"Error disabling task scheduler autostart: {e}")
            return False
    
    def _check_task_scheduler(self) -> bool:
        """Проверяет наличие задачи в Task Scheduler"""
        try:
            result = subprocess.run([
                'schtasks', '/query',
                '/tn', self.task_name
            ], capture_output=True, text=True)
            
            return result.returncode == 0
        except Exception:
            return False
    
    def _enable_registry(self, strategy: str, zapret_path: str) -> bool:
        """Включает автозапуск через реестр"""
        try:
            strategy_path = os.path.join(zapret_path, strategy)
            
            # Открываем ключ автозапуска
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_SET_VALUE
            )
            
            # Устанавливаем значение
            winreg.SetValueEx(
                key,
                "ZapretDiscordYoutube",
                0,
                winreg.REG_SZ,
                f'"{strategy_path}"'
            )
            
            winreg.CloseKey(key)
            return True
            
        except Exception as e:
            print(f"Error enabling registry autostart: {e}")
            return False
    
    def _disable_registry(self) -> bool:
        """Отключает автозапуск через реестр"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_SET_VALUE
            )
            
            try:
                winreg.DeleteValue(key, "ZapretDiscordYoutube")
            except FileNotFoundError:
                pass  # Значение уже отсутствует
            
            winreg.CloseKey(key)
            return True
            
        except Exception as e:
            print(f"Error disabling registry autostart: {e}")
            return False
    
    def _check_registry(self) -> bool:
        """Проверяет наличие записи в реестре"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_READ
            )
            
            try:
                winreg.QueryValueEx(key, "ZapretDiscordYoutube")
                winreg.CloseKey(key)
                return True
            except FileNotFoundError:
                winreg.CloseKey(key)
                return False
                
        except Exception:
            return False
    
    def _enable_service(self, strategy: str, zapret_path: str) -> bool:
        """Включает автозапуск через службу Windows"""
        try:
            # Используем service.bat для установки службы
            service_path = os.path.join(zapret_path, 'service.bat')
            if not os.path.exists(service_path):
                return False
            
            # Запускаем установку службы
            result = subprocess.run([
                service_path, 'install_service'
            ], cwd=zapret_path, capture_output=True, text=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"Error enabling service autostart: {e}")
            return False
    
    def _disable_service(self) -> bool:
        """Отключает автозапуск через службу Windows"""
        try:
            # Останавливаем и удаляем службу
            subprocess.run([
                'sc', 'stop', self.service_name
            ], capture_output=True, text=True)
            
            result = subprocess.run([
                'sc', 'delete', self.service_name
            ], capture_output=True, text=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"Error disabling service autostart: {e}")
            return False
    
    def _check_service(self) -> bool:
        """Проверяет наличие службы"""
        try:
            result = subprocess.run([
                'sc', 'query', self.service_name
            ], capture_output=True, text=True)
            
            return result.returncode == 0
            
        except Exception:
            return False
    
    def get_recommended_method(self) -> str:
        """Возвращает рекомендуемый метод автозапуска"""
        if not self.is_windows:
            return "none"
        
        # Для Windows 11 рекомендуем Task Scheduler
        return "task_scheduler"
    
    def test_autostart(self, method: str = "task_scheduler") -> Dict:
        """Тестирует автозапуск"""
        result = {
            'method': method,
            'supported': self.is_windows,
            'can_create': False,
            'can_delete': False,
            'error': None
        }
        
        if not self.is_windows:
            result['error'] = "Not supported on this platform"
            return result
        
        try:
            # Тестируем создание и удаление
            if method == "task_scheduler":
                result['can_create'] = self._test_task_scheduler_create()
                result['can_delete'] = self._test_task_scheduler_delete()
            elif method == "registry":
                result['can_create'] = self._test_registry_create()
                result['can_delete'] = self._test_registry_delete()
            
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _test_task_scheduler_create(self) -> bool:
        """Тестирует создание задачи"""
        try:
            # Проверяем права на создание задач
            result = subprocess.run([
                'schtasks', '/query', '/fo', 'csv'
            ], capture_output=True, text=True)
            
            return result.returncode == 0
        except Exception:
            return False
    
    def _test_task_scheduler_delete(self) -> bool:
        """Тестирует удаление задачи"""
        # Если можем создавать, то и удалять можем
        return self._test_task_scheduler_create()
    
    def _test_registry_create(self) -> bool:
        """Тестирует запись в реестр"""
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                0,
                winreg.KEY_SET_VALUE
            )
            winreg.CloseKey(key)
            return True
        except Exception:
            return False
    
    def _test_registry_delete(self) -> bool:
        """Тестирует удаление из реестра"""
        return self._test_registry_create()
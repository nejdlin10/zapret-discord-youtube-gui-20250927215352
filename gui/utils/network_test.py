#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Network Tester
Модуль для тестирования доступности сервисов
"""

import requests
import socket
import time
import threading
from typing import Dict, List, Optional
import subprocess
import platform


class NetworkTester:
    """Тестер сетевых соединений"""
    
    def __init__(self):
        self.timeout = 10
        self.test_endpoints = {
            'discord': [
                'https://discord.com',
                'https://discordapp.com',
                'https://discord.gg'
            ],
            'youtube': [
                'https://youtube.com',
                'https://www.youtube.com',
                'https://youtu.be'
            ],
            'general': [
                'https://google.com',
                'https://cloudflare.com',
                'https://1.1.1.1'
            ]
        }
    
    def test_service(self, service: str) -> Dict:
        """Тестирует доступность сервиса"""
        if service not in self.test_endpoints:
            return {
                'service': service,
                'status': 'unknown',
                'error': f'Unknown service: {service}',
                'results': []
            }
        
        results = []
        endpoints = self.test_endpoints[service]
        
        for endpoint in endpoints:
            result = self._test_endpoint(endpoint)
            results.append(result)
        
        # Определяем общий статус
        successful = sum(1 for r in results if r['status'] == 'success')
        total = len(results)
        
        if successful == total:
            status = 'success'
        elif successful > 0:
            status = 'partial'
        else:
            status = 'failed'
        
        return {
            'service': service,
            'status': status,
            'success_rate': successful / total,
            'results': results,
            'timestamp': time.time()
        }
    
    def _test_endpoint(self, url: str) -> Dict:
        """Тестирует конкретный endpoint"""
        start_time = time.time()
        
        try:
            response = requests.get(
                url,
                timeout=self.timeout,
                allow_redirects=True,
                headers={
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                }
            )
            
            end_time = time.time()
            response_time = (end_time - start_time) * 1000  # в миллисекундах
            
            return {
                'url': url,
                'status': 'success',
                'status_code': response.status_code,
                'response_time': round(response_time, 2),
                'error': None
            }
            
        except requests.exceptions.Timeout:
            return {
                'url': url,
                'status': 'timeout',
                'status_code': None,
                'response_time': self.timeout * 1000,
                'error': 'Request timeout'
            }
            
        except requests.exceptions.ConnectionError as e:
            return {
                'url': url,
                'status': 'connection_error',
                'status_code': None,
                'response_time': None,
                'error': str(e)
            }
            
        except Exception as e:
            return {
                'url': url,
                'status': 'error',
                'status_code': None,
                'response_time': None,
                'error': str(e)
            }
    
    def test_dns_resolution(self, domain: str) -> Dict:
        """Тестирует DNS разрешение"""
        try:
            start_time = time.time()
            ip_addresses = socket.gethostbyname_ex(domain)[2]
            end_time = time.time()
            
            return {
                'domain': domain,
                'status': 'success',
                'ip_addresses': ip_addresses,
                'resolution_time': round((end_time - start_time) * 1000, 2),
                'error': None
            }
            
        except socket.gaierror as e:
            return {
                'domain': domain,
                'status': 'failed',
                'ip_addresses': [],
                'resolution_time': None,
                'error': str(e)
            }
    
    def test_port_connectivity(self, host: str, port: int) -> Dict:
        """Тестирует подключение к порту"""
        try:
            start_time = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            
            result = sock.connect_ex((host, port))
            sock.close()
            
            end_time = time.time()
            
            if result == 0:
                return {
                    'host': host,
                    'port': port,
                    'status': 'open',
                    'response_time': round((end_time - start_time) * 1000, 2),
                    'error': None
                }
            else:
                return {
                    'host': host,
                    'port': port,
                    'status': 'closed',
                    'response_time': None,
                    'error': f'Connection failed with code {result}'
                }
                
        except Exception as e:
            return {
                'host': host,
                'port': port,
                'status': 'error',
                'response_time': None,
                'error': str(e)
            }
    
    def ping_test(self, host: str, count: int = 4) -> Dict:
        """Выполняет ping тест"""
        try:
            if platform.system() == "Windows":
                cmd = ['ping', '-n', str(count), host]
            else:
                cmd = ['ping', '-c', str(count), host]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            # Парсим результат ping
            output = result.stdout
            
            if result.returncode == 0:
                # Извлекаем статистику (упрощенно)
                lines = output.split('\n')
                stats = {
                    'packets_sent': count,
                    'packets_received': 0,
                    'packet_loss': 100,
                    'avg_time': None
                }
                
                # Простой парсинг для Windows
                for line in lines:
                    if 'Lost' in line or 'потеряно' in line:
                        # Пытаемся извлечь статистику потерь
                        pass
                
                return {
                    'host': host,
                    'status': 'success',
                    'statistics': stats,
                    'output': output,
                    'error': None
                }
            else:
                return {
                    'host': host,
                    'status': 'failed',
                    'statistics': None,
                    'output': output,
                    'error': result.stderr
                }
                
        except subprocess.TimeoutExpired:
            return {
                'host': host,
                'status': 'timeout',
                'statistics': None,
                'output': None,
                'error': 'Ping timeout'
            }
        except Exception as e:
            return {
                'host': host,
                'status': 'error',
                'statistics': None,
                'output': None,
                'error': str(e)
            }
    
    def comprehensive_test(self, services: List[str] = None) -> Dict:
        """Выполняет комплексное тестирование"""
        if services is None:
            services = ['discord', 'youtube', 'general']
        
        results = {
            'timestamp': time.time(),
            'services': {},
            'dns_tests': {},
            'ping_tests': {},
            'summary': {
                'total_services': len(services),
                'successful_services': 0,
                'failed_services': 0
            }
        }
        
        # Тестируем сервисы
        for service in services:
            service_result = self.test_service(service)
            results['services'][service] = service_result
            
            if service_result['status'] == 'success':
                results['summary']['successful_services'] += 1
            else:
                results['summary']['failed_services'] += 1
        
        # Тестируем DNS для ключевых доменов
        key_domains = ['discord.com', 'youtube.com', 'google.com']
        for domain in key_domains:
            results['dns_tests'][domain] = self.test_dns_resolution(domain)
        
        # Ping тесты
        ping_hosts = ['8.8.8.8', '1.1.1.1', 'discord.com']
        for host in ping_hosts:
            results['ping_tests'][host] = self.ping_test(host)
        
        return results
    
    def test_with_zapret(self, service: str, zapret_running: bool = True) -> Dict:
        """Тестирует сервис с учетом состояния zapret"""
        base_result = self.test_service(service)
        
        result = {
            'service': service,
            'zapret_running': zapret_running,
            'test_result': base_result,
            'recommendation': self._get_recommendation(base_result, zapret_running)
        }
        
        return result
    
    def _get_recommendation(self, test_result: Dict, zapret_running: bool) -> str:
        """Получает рекомендацию на основе результатов теста"""
        status = test_result['status']
        
        if status == 'success':
            if zapret_running:
                return "Сервис работает с zapret. Обход успешен."
            else:
                return "Сервис работает без zapret. Возможно, блокировка отсутствует."
        
        elif status == 'partial':
            if zapret_running:
                return "Частичная доступность с zapret. Попробуйте другую стратегию."
            else:
                return "Частичная доступность без zapret. Возможны проблемы с сетью."
        
        else:  # failed
            if zapret_running:
                return "Сервис недоступен с zapret. Попробуйте другую стратегию или проверьте настройки."
            else:
                return "Сервис недоступен без zapret. Возможна блокировка или проблемы с сетью."
    
    def monitor_service(self, service: str, interval: int = 60, callback=None) -> None:
        """Мониторит сервис с заданным интервалом"""
        def monitor():
            while True:
                result = self.test_service(service)
                if callback:
                    callback(result)
                time.sleep(interval)
        
        thread = threading.Thread(target=monitor, daemon=True)
        thread.start()
    
    def get_network_info(self) -> Dict:
        """Получает информацию о сети"""
        info = {
            'interfaces': [],
            'default_gateway': None,
            'dns_servers': [],
            'public_ip': None
        }
        
        try:
            # Получаем публичный IP
            response = requests.get('https://httpbin.org/ip', timeout=5)
            if response.status_code == 200:
                info['public_ip'] = response.json().get('origin')
        except:
            pass
        
        # Дополнительная информация о сети может быть добавлена здесь
        
        return info
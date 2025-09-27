#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Создание иконки для Zapret GUI
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    def create_icon():
        # Создаем изображение 64x64
        size = 64
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Рисуем фон (щит)
        shield_color = (52, 152, 219)  # Синий
        points = [
            (size//2, 5),           # Верх
            (size-5, size//3),      # Правый верх
            (size-5, size*2//3),    # Правый низ
            (size//2, size-5),      # Низ
            (5, size*2//3),         # Левый низ
            (5, size//3),           # Левый верх
        ]
        draw.polygon(points, fill=shield_color)
        
        # Рисуем замок
        lock_color = (255, 255, 255)  # Белый
        
        # Тело замка
        lock_body = [
            (size//2 - 8, size//2 + 2),
            (size//2 + 8, size//2 + 2),
            (size//2 + 8, size//2 + 12),
            (size//2 - 8, size//2 + 12)
        ]
        draw.rectangle(lock_body, fill=lock_color)
        
        # Дужка замка
        draw.arc([size//2 - 6, size//2 - 6, size//2 + 6, size//2 + 6], 
                start=0, end=180, fill=lock_color, width=2)
        
        # Замочная скважина
        draw.ellipse([size//2 - 2, size//2 + 5, size//2 + 2, size//2 + 9], 
                    fill=shield_color)
        
        # Сохраняем как PNG
        img.save('assets/icon.png', 'PNG')
        
        # Создаем ICO файл (если возможно)
        try:
            # Создаем несколько размеров для ICO
            sizes = [16, 32, 48, 64]
            images = []
            
            for ico_size in sizes:
                resized = img.resize((ico_size, ico_size), Image.Resampling.LANCZOS)
                images.append(resized)
            
            # Сохраняем как ICO
            images[0].save('assets/icon.ico', format='ICO', sizes=[(s, s) for s in sizes])
            print("Иконки созданы: assets/icon.png и assets/icon.ico")
            
        except Exception as e:
            print(f"Не удалось создать ICO файл: {e}")
            print("Создана только PNG иконка: assets/icon.png")
    
    if __name__ == "__main__":
        # Создаем папку assets если её нет
        if not os.path.exists('assets'):
            os.makedirs('assets')
        
        create_icon()

except ImportError:
    print("Pillow не установлен. Установите: pip install pillow")
    print("Создаем простую текстовую иконку...")
    
    # Создаем простую текстовую иконку
    if not os.path.exists('assets'):
        os.makedirs('assets')
    
    # Создаем простой файл-заглушку
    with open('assets/icon.txt', 'w') as f:
        f.write("Zapret GUI Icon Placeholder")
    
    print("Создан файл-заглушка: assets/icon.txt")
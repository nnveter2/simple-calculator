#!/usr/bin/env python3
"""Простой калькулятор"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b

def main():
    print("=== Простой калькулятор ===")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("0. Выход")
    
    while True:
        choice = input("\nВыберите операцию (0-4): ")
        
        if choice == '0':
            print("До свидания!")
            break
        
        if choice not in ['1', '2', '3', '4']:
            print("Неверный выбор. Попробуйте снова.")
            continue
        
        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: введите корректное число")
            continue
        
        if choice == '1':
            print(f"Результат: {add(a, b)}")
        elif choice == '2':
            print(f"Результат: {subtract(a, b)}")
        elif choice == '3':
            print(f"Результат: {multiply(a, b)}")
        elif choice == '4':
            result = divide(a, b)
            print(f"Результат: {result}")

if __name__ == "__main__":
    main()


# Лабораторна робота
# Тема: Основи програмування на Python

print("ЛАБОРАТОРНА РОБОТА: ОСНОВИ PYTHON")


# 1. ОСНОВНІ ТИПИ ДАНИХ

print("\n1. ОСНОВНІ ТИПИ ДАНИХ")

a = "змінна з текстом"
a1 = 'a'
b = 1
b1 = 1.1

c = ["a", 1, 1.25, "Слово", a]  # List
d = {"a": "Слово", "b": 1, a: b}  # Dict
e = ("a", a)  # Tuple
f = {"ss", a + str(b)}  # Set

print("Рядок:", a)
print("Символ:", a1)
print("Ціле число:", b)
print("Дробове число:", b1)
print("Список:", c)
print("Словник:", d)
print("Кортеж:", e)
print("Набір:", f)


# 2. ВБУДОВАНІ КОНСТАНТИ ТА ЗАРЕЗЕРВОВАНІ СЛОВА

print("\n2. КОНСТАНТИ ТА ЗАРЕЗЕРВОВАНІ СЛОВА")

import keyword

print("Константа True:", True)
print("Константа False:", False)
print("Константа None:", None)

print("Зарезервовані слова Python:")
print(keyword.kwlist)


# 3. ВБУДОВАНІ ФУНКЦІЇ

print("\n3. ВБУДОВАНІ ФУНКЦІЇ")

print("abs(-12.5) =", abs(-12.5))
print("len('Python') =", len("Python"))
print("round(3.14159, 2) =", round(3.14159, 2))


# 4. ЦИКЛИ

print("\n4. ЦИКЛИ")

letters = ["a", "b", "c"]

print("Цикл for:")
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")

print("Цикл while:")
number = 1
while number <= 3:
    print("Число:", number)
    number += 1


# 5. РОЗГАЛУЖЕННЯ IF

print("\n5. РОЗГАЛУЖЕННЯ")

temperature = 18

if temperature > 25:
    print("На вулиці спекотно")
elif temperature >= 15:
    print("На вулиці тепло")
else:
    print("На вулиці холодно")


# 6. ОБРОБКА ПОМИЛОК TRY / EXCEPT / FINALLY

print("\n6. ОБРОБКА ПОМИЛОК")

A = 0

try:
    print("Результат:", 10 / A)
except ZeroDivisionError as error:
    print("Виникла помилка:", error)
finally:
    print("Блок finally виконався")


# 7. КОНТЕКСТНИЙ МЕНЕДЖЕР WITH

print("\n7. КОНТЕКСТНИЙ МЕНЕДЖЕР")

from pathlib import Path

file_path = Path(__file__).with_name("example.txt")

with open(file_path, "w", encoding="utf-8") as file:
    file.write("Це приклад роботи з файлом Python.\n")
    file.write("Контекстний менеджер with автоматично закриває файл.")

with open(file_path, "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}) {line.strip()}")


# 8. ЛЯМБДА-ФУНКЦІЇ

print("\n8. ЛЯМБДА-ФУНКЦІЇ")

def add_numbers(a, b):
    return a + b

addition = lambda a, b: a + b

print("Звичайна функція:", add_numbers(5, 3))
print("Лямбда-функція:", addition(5, 3))
print("Лямбда з іншими числами:", addition(10, 20))


print("\nЛАБОРАТОРНУ РОБОТУ ЗАВЕРШЕНО!")

# Задача 3. Есть длина и ширина склада, а также длина и ширина стола.
#           Напишите программу, которая запрашивает эти данные у пользователя,
#           вычисляет и выводит в консоль, сколько столов поместиться на склад
from Lesson03.task_04 import storage_height, storage_length

# 1. Запрашиваем параметры скалада и стола у пользователя
storage_length = float(input("Введите длину склада: "))
storage_width = float(input("Введите ширину склада: "))
table_length = float(input("Введите длину стола: "))
table_width = float(input("Введите ширину стола: "))

tables_in_length = storage_length // table_length
tables_in_width = storage_width // table_width

tables = tables_in_length * tables_in_width

print(tables)
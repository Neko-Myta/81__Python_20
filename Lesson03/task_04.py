# Задача 3
# Исходные данные: есть склад размером 30 на 40 и высотой 20
#                  размер коробки - 5 x 8 x 4
# Напишите программу, которая сохраняет эти данные в переменные, вычисляет и
# выводит в консоль сколько коробок поместиться на складе

# Длина склада
storage_length = 40

# Ширина склада
storage_width = 30

# Высота склада
storage_height = 20

# Переменные для размеров коробки
box_length = 8
box_width = 5
box_height = 4

storage_volume = storage_length * storage_width * storage_height

box_volume = box_length * box_width * box_height

box_count = storage_volume / box_volume

print("На складе постится", )
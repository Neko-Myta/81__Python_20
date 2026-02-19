# Задача 1: есть склад размером 30 на 40 и высотой 20,
#           размер коробки - 5 х 8 х 4. Напишите программу, которая
#           сохраняет эти данные в переменных, вычисляет и выводит в
#           консоль сколько коробок поместиться на складе.
from Lesson06.task_05 import num_1


# 1. Создаём необходимые функции
# 1.1 Создаём функцию, которая считает объем по переданным параметрам
def get_volume(length, width, height):
    volume = length * width * height
    return volume

# 1.2 Создаём функцию, которая считает количество коробок, которые мы можем
#  расположить на складе
def get_box_gty_store(storage_volume, box_volume, num_of_boxes):
    numbesrs = storage_volume // box_volume
    return num_of_boxes
# 2. Сохранение значений в переменные
storage_length = 40
storage_width = 30
storage_height = 20
box_length = 8
box_width = 5
box_height = 4

storage_volume = get_volume(storage_length, storage_width, storage_height)
box_volume = get_volume( box_height,box_width,box_length)

num_of_boxes = get_box_gty_store(storage_volume, box_volume)

print("Количество коробок; ",num_of_boxes)
# Задача: Есть список чисел - [15, 8, 94, 3, 10, 45, 1]
# Напишите программу, которая определяет минимальное значение из списка
#  и выводит его в консоль

numbers = [15, 8, 94, 3, 10, 45, 1]

min_list_item = numbers[0]

for number in numbers:
    if number < min_list_item:
        min_list_item = number

print(min_list_item)

# Задача: Дан список чисел - [8, 4, 8, 2, 3, 5]
#         Напишите программу, которая выводит все значения списка на экран,
#         каждое значение с новой строки
numbers = [8, 4, 8, 2, 3, 5]
list_length = len(numbers)
index = 0
while index < list_length:
    print(numbers[index])
    index += 1

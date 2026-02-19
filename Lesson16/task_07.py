# Создайте список чисел  и напишите программу, которая находит и выводит на экран среднее арифметическое чисел списка
# Создайте массив строк, на основании этого массива создайте новый, который содержит длины каждого элемента исходного списка


numbers = [10, 13, -4, 34, 0, -12, 4]
sum = 0

for number in numbers:
    sum += number
    result = sum / len(numbers)
    print("Среднее арифметическое", result)
    break

print()

fruits = ["apple", "banana", "orange", "pear"]

for fruit in fruits:
    length = len(fruit)
    print(length)

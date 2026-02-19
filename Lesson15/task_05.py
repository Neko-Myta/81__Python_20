# Задача: есть список чисел [5, 8, -4, 3, 8, -2]
# Найти первое отрицательное число

numbers = [5, 8, -4, 3, 8, -2]

for number in numbers:
    if number < 0:
        print(number)
        break

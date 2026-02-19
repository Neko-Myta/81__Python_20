# Задача 1
# Ввести целое число.
# Если число положительное, вывести POSITIVE,
# если отрицательное — NEGATIVE,
# если равно нулю — ZERO
number = float(input("Введите любое число: "))
while number:
    if number > 0:
        print("POSITIVE")
    elif number < 0:
        print("NEGATIVE")
    elif number == 0:
        print("ZERO")
    else:
        print("ошибка при написание числа!")
    break

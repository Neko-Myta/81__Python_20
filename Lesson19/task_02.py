# Задача 1. Необходимо сформировать список, в котором будут
# присутствовать все числа от 1 до 10, кроме 4 и 8
numbers = []
i = 1
while i <= 10:
    if i == 4 or i == 8:
        i += 1
        continue

    numbers.append(i)
    i += 1

print(numbers)


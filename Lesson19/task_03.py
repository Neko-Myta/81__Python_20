# Задача 2. Поменять местами максимальное и минимальное значение
# в списке (применяя декларативный способ)
numbers = [3, 5, 2, 8, -1, 30]

# min_num = min(numbers)
# max_num = max(numbers)

min_index = numbers.index(min(min_num))
max_index = numbers.index(max(max_num))

temp_max = numbers[max_index]
numbers[max_index] = min_index
numbers[min_index] = temp_max
print(numbers)

# Задача: Есть список чисел - [3, 8, 4, 3, 3, 45, 3]
# Посчитать сколько раз число 3 встречается в списке

numbers = [3, 8, 4, 3, 3, 45, 3]
value = 3
count = 0
for number in numbers:
    if number == value:
        count += 1
print(count)





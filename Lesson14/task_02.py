# Задача 2: Найти количество чётных чисел от 1 до n
count = 0
n = 6
for i in range(1, n + 1):
    if i % 2 == 0:
        count += 1

print(count)

count = 0
n = 10
for i in range(1, n + 1):
    if i % 2 == 0:
        count += 1

print(count)
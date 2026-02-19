# Явная инициализация списка позволяет создать, сразу наполненный данными,
# новый список
numbers = [8, -7, 10, 60]
fruits = ["apple", "peach", "cherry"]

print(numbers)
print(fruits)

print(fruits[2])

numbers[3] = 50
print(numbers)

result = len(numbers) + len(fruits)
print(result)

composition = numbers[0] * numbers[2]
print(composition)

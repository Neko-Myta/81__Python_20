numbers = [3, 9, -4, 0, 1, 5]
numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)

numbers.sort(reverse=True)

print(numbers[0])

numbersr = [50, 34, 3, 4, 5]

print(numbersr[len(numbersr) - 1])

names = ["боба", "игорь", "биба","Олежа"]
names.sort(key=len)
print(names)

names.sort(key=len, reverse=True)
print(names)

names.sort()
print(names)
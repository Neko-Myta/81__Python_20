numbers = [12, 8, 4, 3, 0, 45, -2]

positive = 0
negative = 0

for number in numbers:
    if number >= 0:
        positive += 1
    elif number < 0:
        negative += 1

print(positive)
print(negative)

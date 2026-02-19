numbers = [15, 8, 94, 3, 10, 45, 1]

min_list_item = numbers[0]
i = 0
while i < len(numbers):
    if numbers[i] < min_list_item:
        min_list_item = numbers[i]
    i += 1

print(min_list_item)

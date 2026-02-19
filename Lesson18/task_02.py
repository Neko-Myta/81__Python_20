num = 5
copy_num = num

print(num)
print(copy_num)

copy_num =  10

print(num)
print(copy_num)

numbers_list = [3, 5, 1]

copy_numbers_list = numbers_list

print(numbers_list)
print(copy_numbers_list)

copy_numbers_list.append(33)

print(numbers_list)
print(copy_numbers_list)

numbers_list.append(-9)

print(numbers_list)
print(copy_numbers_list)

# ! Вывод. Списки и другие сложные структуры данных нельзя копировать как примитивные,
# то есть просто приравнивая переменные. Так нельзя делать, потому что в переменной
# numbers_list не хранится список - там храниться ссылка на список, который находится
# где-то в памяти
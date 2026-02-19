# Переменная number будет типа int, потому что мы ей присвоили целое число
number = 5
print(type(number))

# Переменная value имеет тип str, потому что мы выполнили преобразование
# с помощью метода str. 5 -> "5". При этом сама переменная number свой тип не
# изменяет

value = str(number)
print(type(value))
print(type(number))
string_float = "5.7"


# Аналогично функции int функция float преобразует строку в тип float,
# поэтому переменная float_number будет типа float и с ней можно совершать
# математические операции
# ВАЖНО! Дробное число в строке должно быть записано через точку,
# а не через запятую, иначе функция float будет выдавать ошибку
float_number = float(string_float)

print(float_number + 1)
print(type(float_number))
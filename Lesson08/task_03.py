# Логические операторы
# and (И), or (ИЛИ), not(НЕ)

a = True
b = True
c = False
d = False

# Логические операторы применимы к логическим типам данных,
# то есть логический оператор мы можем поставить между двумя
# bool значениями, при этом в ответе мы тоже получаем bool значение
x = a and c
print(x)

x = c or d
print(x)

x = b and not d

y = 15
z = 10

x = y != z and d
print(x)

x = y >= 14 or z == 10
print(x)

x = y > 10 and y <= 40
print(x)
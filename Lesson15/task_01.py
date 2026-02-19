string_example = "Hello"
length = len(string_example)
print("Длина строки", length)

list_1 = []
list_2 = []

# Добавление значения в список
# append - это функция, которая принадлежит спискам, то есть
# является методом
# Метод является поведением конкретного объект (в данном случае списка)
# Поэтому вызвать метод без указания списка нельзя (как мы вызываем обычную функцию)
list_1.append(12)
print(list_1)

list_1.append(30)
print(list_1)

# В метод append можно передавать значение через переменную
nunber = 44
list_1.append(nunber)
print(list_1)


list_2.append(8)
list_2.append(19)
list_2.append(-7)
print(list_2)

list_2[1] = 30
print(list_2)

# Мы можем прочитать значение конкретной ячейки конкретного списка,
# сли обратимся к списку и укажем номер ячейки (индекс)
print(list_2[1])

print(len(list_2))
# Метод remove
# Позволяет удалить определённое значение, но только его
# первое вхождение в список

numbers_list = [2, 3, 5, 10, 9, 11, 3]
# Удалить первое вхождение числа 3 в списке numbers_list
numbers_list.remove(3)
print(numbers_list)

# Удалить первое вхождение числа 12 в списке numbers_list
# ! Если элемент, который мы хотим удалить не найден, то будет ошибка
# numbers_list.remove(12)
# print(numbers_list)

# Удалить из списка фруктов все яблоки
fruits = ["apple", "cherry", "grape", "apple", "banana", "apple", "kiwi"]
for fruit in fruits:
    if fruit == "apple":
        fruits.remove("apple")
print(fruits)

print()

# Удалить из списка фруктов все элементы равные заданному, если элемент отсутствует, то
# показывать соответствующее сообщение
new_fruits = ["apple", "cherry", "grape", "cherry", "apple", "banana", "apple", "kiwi"]


def filter_list(list, value):
    is_value_in_list = False
    for fruit in list:
        if fruit == value:
            is_value_in_list = True
            break

    for element in list:
        if element == value:
            list.remove(value)
    else:
        print(value)

filter_list(new_fruits, "apple")
filter_list(new_fruits, "cherry")
print(new_fruits)

filter_list(["red", "blue", "pink", "blue"], "blue")
print(new_fruits)
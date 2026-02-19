# Задача 3: Создать функцию, которая принимает список и возвращает
# его копию
def custom_copy(list):
    #    1 шаг. Создаём пустой список
    copy_list = []
    #    2 шаг. Создайм цикл для копирования элементов
    #    из исходного списка в новый список copy_list
    for item in list:
        copy_list.append(item)
    return copy_list

numbers = [4, 2, 8, 10]
new_list = custom_copy(numbers)
print(new_list)
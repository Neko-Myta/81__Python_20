# Написать функцию, которая
# Принимает список чисел
# Копирует его
# Удаляет все отрицательные числа
# Сортирует список по убыванию
# Возвращает новый список


def create_new_list(numbers_list):
    new_list = numbers_list.copy()
    for target_item in new_list[:]:
        if target_item <= 0:
            new_list.remove(target_item)
    new_list.sort(reverse=True)
    return new_list


print(create_new_list([5, 78, 4.5, -6, -3, 0, 1]))




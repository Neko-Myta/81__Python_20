# Задача 4. Написать программу, которая может копировать список, затем
# находить в нем определённый элемент и после этого элемента добавлять новый

def create_new_improved_lis(list, new_list, target_item):
    copy_list = list.copy()
    is_target_item_in_list = False
    for element in copy_list:
        if element == target_item:
            target_index = copy_list.index(target_item)
            copy_list.insert(target_index + 1, new_list)
            is_target_item_in_list = True
    if not is_target_item_in_list:
        print(target_item)
    else:
        return copy_list
print(create_new_improved_lis([1,2,3], 2.5, 2))
print(create_new_improved_lis([1,2,3], 4.5, 4))

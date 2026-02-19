list_students = ["Oleg", "David", "John", "Misha", "Anna"]
list_balls = [80, 63, 20, 95, 95]


def new_info(task_list, info_type):
    if info_type == "student":
        new_item = input("Введите имя нового студента: ")
        if new_item:
            task_list.append(new_item)
            print(list_students)
            print("Студент успешно добавлен")
        else:
            print("Имя не введено")

    elif info_type == "ball":
        new_item = input("Введите оценку: ")
        if new_item.isdigit():
            task_list.append(int(new_item))
            print(list_balls)
            print("Оценка успешно добавлена")
        else:
            print("Оценка должна быть числом")


while True:
    print("Меню действий")
    print("1 - Показать список студентов")
    print("2 - Показать список оценок")
    print("3 - Добавить студента в список")
    print("4 - Добавить оценку в список")
    print("5 - Выход")

    use_menu = input("Выберите одно из действий: ")

    if use_menu == "1":
        print(list_students)
    elif use_menu == "2":
        print(list_balls)
    elif use_menu == "3":
        new_info(list_students, "student")
    elif use_menu == "4":
        new_info(list_balls, "ball")
    elif use_menu == "5":
        print("Программа завершена")
        break
    else:
        print("Некорректный запрос")

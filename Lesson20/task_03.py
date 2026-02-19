list_students = ["Oleg", "David", "John", "Misha", "Anna"]
list_balls = [80, 63, 20, 95, 95]


def new_info(task_list):
    new_task = input("Введите нового студента: ")
    if new_task:
        task_list.append(new_task)
        print(list_students)
        print("Задач успешно добавлена")
    elif new_task:
        task_list.append(int(new_task))
        print(list_balls)
        print("Задач успешно добавлена")
    else:
        print("Задача не добавлена. Вы возвращаетесь в главное меню")



while True:
    print("Меню действий")
    print("1 - Показать список студентов")
    print("2 - Показать список оценок")
    print("3 - Добавить студентов в список")
    print("4 - Добавить оценку в список")
    print("5 - Выход")

    use_menu = input("Выберите одно из действий: ")
    if use_menu == "1":
        print(list_students)
    elif use_menu == "2":
        print(list_balls)
    elif use_menu == "3":
        new_info(list_students)
    elif use_menu == "4":
        new_info(list_balls)
    elif use_menu == "5":
        print("Програма завершена")
        break
    else:
        print("Некоректный запрос")

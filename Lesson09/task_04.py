# Задача 3: Написать функцию, которая определяет нужно ли человек идти на работу
#           по следующим критериям: рабочий ли сегодня день и отпуск
def check_should_work(is_working_day, is_vecation):
    result = is_working_day and not is_vecation
    return result

print(check_should_work(True, False))
print(check_should_work(True, True))
print(check_should_work(False, False))
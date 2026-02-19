# Задача 2: Напишите функцию, котора определяет сдал ли студент экзамен и
#           и возвращает True, если сдал и False, если не сдал
#           Для успешной сдачи экзамена студенту необходимо иметь два зачёта,
#           а также получить балл не ниже 80 на самом экзамене
#           Функция имеет три параметра (сданы ли первый и второй зачёты и балл за экзамен)
#           Для демонстрации результата вызовите функцию несколько раз с различными аргументами
#           и выведите результат в консоль

def check_is_exam_passed(is_first_test_passed, is_second_test_passed, exam_rate):
    is_all_test_passed  = is_first_test_passed and is_second_test_passed
    is_rate_enough = exam_rate >= 80
    exam_result = is_all_test_passed and is_rate_enough
    return exam_result

print(check_is_exam_passed(True, True, 70))
print(check_is_exam_passed(True, True, 91))
print(check_is_exam_passed(False, True, 80))
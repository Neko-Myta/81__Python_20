
# Задача 1: Напишите функцию, которая должна принимать целое число
#           Функция должна возвращать True, если число положительное четное или
#           отрицательное
def check_positive_even_or_negative(number):
    # Способ 2. Сразу пишем все выражения одной строкой
    result = (number % 2 == 0 and number > 0) or (number < 0)
    return result

print(check_positive_even_or_negative(10))
print(check_positive_even_or_negative(-1))
print(check_positive_even_or_negative(9))
# result = -12 > 0 and -12 % 2 == 0 or -12 < 0 ->  False and True or True -> False or True -> True
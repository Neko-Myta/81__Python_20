# Задача 1: Напишите функцию, которая должна принимать целое число
#           Функция должна возвращать True, если число положительное четное или
#           отрицательное
def check_positive_even_or_negative(number):
    is_positive = number > 0
    is_even = number % 2 == 0
    is_negative = number < 0
    is_positive_even = is_positive and is_even
    result = is_positive_even or is_negative
    return result

print(check_positive_even_or_negative(10))
print(check_positive_even_or_negative(-1))
print(check_positive_even_or_negative(9))
# is_positive_even = 9 > 0 and 9 % 2 == 0 -> true and 1 == 0 -> true and false -> false
# result = false or 9 < 0 -> false or false -> false

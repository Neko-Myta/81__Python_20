# Задача необходимо проверить является ли число четным и
# большим, чем 20. Проверку должна делать функция и возвращать результат
# Число должен вводить пользователь

def check_even_and_more_20(number):
    result = number % 2 == 0 and number > 20
    return result

# Получаем значение из консоли
value = int(input("Введите целое чисто: "))


bool_result = check_even_and_more_20(value)

print("Являеться ли число чётным и большим 20:", bool_result)
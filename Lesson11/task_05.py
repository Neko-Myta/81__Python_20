# Задача 3: Необходимо создать функцию с 3-мя параметрами - первое число, второе число и действие
#           Действие необходимо передавать в следующем виде: +, -, * или / (строки)
#           В зависимости от переданного 3-го параметра программа должна выполнить соответствующее
#           действие с двумя числами и вернуть результат. Эти данные необходимо запрашивать у пользователя

def calculate(first_number, second_number, operation):
    if operation == "+":
        return first_number + second_number
    elif operation == "-":
        return first_number - second_number
    elif operation == "*":
        return first_number * second_number
    elif operation == "/":
        if second_number == 0:
            return 0
        return first_number / second_number
    else:
        return "Неизвестная операция"


# 2. Получаем данные
first_num = float(input("Введите первое число: "))
second_num = float(input("Введите второе число: "))
action = input("ведите одну из операций (+, -, *, /): ")

print(calculate(first_num, second_num, action))
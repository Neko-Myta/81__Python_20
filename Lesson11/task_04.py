# Задача 2: Необходимо создать функцию, которая будет проверять данные
#           для авторизации, которые вводит пользователь. Внутри функции необходимо
#           выполнять проверку данных на соответсвие с правильными данными и если данные
#           пользователья верны - возвращать соответствующее сообщение

login = "user1"
password = "abc1223"

def chek_auth_data(user_login, user_password):
    if user_login == login and user_password == password:
        message = "Данные введены правильно. Доступ разрешен"
    else:
        message = "Данные введены правильно. Доступ запрешен"
        return message

input_user_login = input("Введите логин: ")
input_user_password = input("Введите пароль: ")

result_message = chek_auth_data(input_user_login, input_user_password)
print(result_message)
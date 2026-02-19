# Задача 1: Напишите функцию приветствия, которая выводит сообщение
# "Привет, <имя>" 3 раза
counter = 0
name = "Введите имя"
def greering(name):
    for i in range(3):
        print("Привет", name)

greering("dima")

# Задача 2: Напишите функцию приветствия, которая выводит сообщение
# "Привет, <имя>"
# Поприветствовать Машу 3 раза
# Поприветствовать Мишу 5 раз


def greet_person(name):
    print("Привет,", name)

for i in range(3):
    greet_person("Mascha")

print()

for i in range(5):
    greet_person("Micha")
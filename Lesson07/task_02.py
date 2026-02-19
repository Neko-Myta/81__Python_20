# Задача 2: Напишите программу, которая запрашивает у пользователя следующие данные:
#           - заработная плата в час
#           - количество часов, которые он отработал
#           - размер премии
#           - ставка подоходного налога
#           Программа должна сохранять эти данные в переменные, вычислять
#           и выводить в консоль заработную плату, которую получит сотрудник
#    При этом программа должна содержать две функции - для расчёта заработной платы
#    брутто и нетто
from Lesson02.task_02 import salary_per_hour


# Создаём функцию для расчёта зарплаты до вычета налога
def calculate_gross_salary(hourly_rate, worked_hours, bonus):
    gross_salary = hourly_rate * worked_hours + bonus
    return gross_salary

# Создаём функцию для расчёта зарплаты после вычета налогов
def calcualate_net_salary(gross, tax):
    net_salary = gross - gross * tax / 100
    return net_salary

# Получаем необходимые данные
salary_per_hour = float(input("Введите заработную плату в час: "))
hours = float(input("Введите количество отработанных часов: "))
fixed_bonus = float(input("Введите сумму бонуса: "))
tax_rate = int(input("Введите ставку налога, %: "))

gross_result = calculate_gross_salary(salary_per_hour, hours, fixed_bonus)
net_result = calcualate_net_salary(gross_result, tax_rate)

print(net_result)
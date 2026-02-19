# Задача 3: Напишите программу, которая помогает рассчитать общую стоимость поездки на
#           автомобиле и сформировать отчёт
#           Необходимо создать 3 функции
#           1. Запрашивает данные у пользователя и передаёт их дальше для расчёта
#              - расстояние
#              - расход топлива на 100км
#              - цену топлива за 1 л
#          2. Вычисляет общую стоимость топлива для поездки
#          3. Формирует текстовый отчёт о поездке
#              - расстояние
#              - расход топлива на 100км
#              - цена топлива за 1 л
#              - общая стоимость
def calculate_trip_cost(distance, fuel_consumption, fuel_cost):
    trip_cost = distance * (fuel_consumption/100) * fuel_cost
    generate_trip_report(distance, fuel_consumption, fuel_cost, trip_cost)

def get_trip_info():
    distance = float(input("Разтояние "))
    fuel_consumption = float(input("разход топлива на 100 км "))
    fuel_cost = float(input("цена топлива "))
    calculate_trip_cost(distance, fuel_consumption, fuel_cost)

def generate_trip_report(distance, fuel_consumption, fuel_cost, trip_cost):
    print("растояние", distance)
    print("разход топлива", fuel_consumption)
    print("цена топлива", fuel_cost)
    print("обшая стоимось топлива", trip_cost)

get_trip_info()

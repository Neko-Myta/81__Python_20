# Метод pop
# Удаляет и возвращает элемент по определённому индексу, если
# в метод pop не передавать индекс, тогда он просто удаляет последний элемент

cities_list = ["Berlin", "Paris", "Warsaw"]

cities_list.pop(1)
print(cities_list)

last_element = cities_list.pop()
print(cities_list)
print(last_element)
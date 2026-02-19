#Исходные данные: есть склад размером 28 на 12, длина стола – 4,
#ширина стола - 2. Напишите
   #программу, которая сохраняет эти данные в переменных,
   #вычисляет и выводит в консоль, сколько столов поместится на
   #склад. В программе должна быть отдельная функция,
   #которая вычисляет площадь (независимо от того, площадь чего
   #вычисляется, стола или склада).


def get_volume(length, width):
    volume = length * width
    return volume

def get_tables_gty_store(storage_volume, tables_volume, ):
    num_of_tables= storage_volume // tables_volume
    return num_of_tables

storage_length = 28
storage_width = 12

tables_length = 4
tables_width = 2
            
storage_volume = get_volume(storage_length, storage_width)
tables_volume = get_volume(tables_length, tables_width)

num_of_tables = get_tables_gty_store(storage_volume, tables_volume)

print("Количество столов ", num_of_tables)








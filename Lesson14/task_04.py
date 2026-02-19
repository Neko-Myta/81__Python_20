# Задача 3: Необходимо релизовать логику которая позволяет выводить
#             на экран число, возведённое в заданную степень

def pwr(num, n):
    result = 1
    for _ in range(n):
        result *= num


    print("Число", num, "", n, ":", result)
    print(f"Число", num, "", n, ":", result)

pwr(2, 4)
pwr(3, 3)

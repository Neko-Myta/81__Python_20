def print_dif(num_1, num_2 ):
    dif_values = num_1 - num_2
    print(dif_values)
    return dif_values


values_1 = float(input("Введите первое число: "))
values_2 = float(input("Введите второе число: "))


print_dif(values_1 - values_2)
print_dif(values_1 - values_1)
print_dif(values_2 - values_1)



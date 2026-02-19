# Функция bool ожет преобразовывать числа (и другие типы) в bool
# 0 -> False
# 1 -> True (все числовые значения, кроме 0 будут преобразовываться в True)
print(bool(0))
print(bool(1))
print(bool(5))
print(bool(-1))
print(int(True))
print(int(False))


# Любая строка, кроме пустое, то есть та, что содержит
# символы(любые) будет преобразована в True
print(bool(0.5))
print(bool(""))
print(bool("False"))
# Задача: поблизости от Вашего дома есть два магазина - Lidl и Kaufland
#         Написать функцию, которая позволяет определить, можете ли Вы
#         сейчас купить продукты или нет
#         Функция должна иметь два параметра - is_lidl_open и is_kaufland_open
#         Функция должна возвращать True, если хотя бы один магазин открыт
#         Создайте две переменные для каждого магазина, содержащие значение, открыт ли
#         магазин
#         Вызовите функцию и выведите результат её работы на экран таким образом:
#         "Можно ли сейчас купить продукты? - <bool ответ>

def can_we_buy_grocesies(is_lidl_open, is_kaufland_open):
    can_buy = is_lidl_open or is_kaufland_open
    return can_buy

lidl_open = False
kaufland_open = False

grocesies_bougth = can_we_buy_grocesies(lidl_open, kaufland_open)

print("можете ли сейчас купить продукты :", grocesies_bougth)
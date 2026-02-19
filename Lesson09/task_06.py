# Определение статуса офиса с учётом времени, выходных и праздников.
# Офис открыт в любой день, кроме выходных и праздников,
# если на часах время в диапазоне либо с 8 до 12 ч. включительно, либо с 14 до 18 ч.
# включительно (учитываем только часы, без минут).

def check_office(is_weekend, is_vecation, morning_time,evening_time):
    work = not is_weekend and not is_vecation
    working_hours_morning = morning_time >= 8 or morning_time <= 12,
    working_hours_evening = evening_time >= 14 or evening_time <= 18
    working_hours = working_hours_morning or working_hours_evening
    result = work and working_hours
    return result

print(check_office(False, False, 8,15))
print(check_office(False, True, 12,16))
print(check_office(True, False, 8,16))
print(check_office(True, True, 8,16))




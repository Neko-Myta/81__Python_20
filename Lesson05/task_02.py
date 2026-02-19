eur_to_usd_rate = 1.09
cookie_usd_price = 3.25
weffles_usd_price = 4.40
cookie_count = 0.5
woffles_count = 1.5
money_eur = 10

cookie_cost_usd = round(cookie_count + cookie_usd_price, 2)
weffles_cost_usd = round(woffles_count + weffles_usd_price, 2)
total_cost_usd = round(cookie_cost_usd + weffles_cost_usd, 2)

total_cost_usd = round(total_cost_usd / eur_to_usd_rate, 2)

money_eur = total_cost_usd - money_eur

print("После покупок осталось ", money_eur, "eur")
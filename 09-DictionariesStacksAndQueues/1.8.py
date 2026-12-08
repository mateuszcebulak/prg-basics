price_list = {
'T-shirt': 19.99,
'Jeans': 49.99,
'Jacket': 89.99,
'Sneakers': 59.99,
'Hat': 15.99
}
print(price_list)
total = 0
for key,value in price_list.items():
    total += value
print(total)

for price in price_list:
    price_list[price] -= price_list[price]/10
print(price_list)
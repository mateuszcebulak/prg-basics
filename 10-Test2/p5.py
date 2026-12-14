def f(s_cart, p_list, c_wallet):
    total = 0

    for i in s_cart:
        total += s_cart[i] * p_list[i]

    if total > c_wallet:
        return False
    else:
        return True

cart = {"juice": 3, "bread": 1, "milk": 2}

prices = {"milk": 1.49, "lettuce": 2.09,
          "juice": 1.19, "bread": 1.99}
print(f(cart, prices, 8))


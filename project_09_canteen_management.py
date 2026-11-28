menu = {
    "Idli": 30,
    "Dosa": 50,
    "Juice": 40
}

stock = {
    "Idli": 20,
    "Dosa": 10,
    "Juice": 8
}

orders = [
    ("Idli", 3),
    ("Dosa", 2),
    ("Juice", 10),
    ("Tea", 1),
    ("Idli", 2)
]

total_sales = 0

print("CANTEEN ORDER REPORT")

for item, quantity in orders:

    if item not in menu or quantity <= 0:
        print("Rejected:", item, "- invalid item or quantity")

    elif quantity > stock[item]:
        print("Rejected:", item, "- insufficient stock")

    else:
        cost = menu[item] * quantity
        stock[item] -= quantity
        total_sales += cost

        print(
            "Accepted:", item,
            "x", quantity,
            "= Rs.", cost
        )

print("Total sales: Rs.", total_sales)
print("Remaining stock:", stock)

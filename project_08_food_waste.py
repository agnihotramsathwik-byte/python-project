daily_meals = [
    ("Monday", 200, 190),
    ("Tuesday", 180, 150),
    ("Wednesday", 220, 215),
    ("Thursday", 160, 130)
]

excessive_days = 0

print("FOOD WASTE REPORT")

for day, prepared, served in daily_meals:

    if prepared <= 0 or served < 0 or served > prepared:
        print(day, ": Invalid data")

    else:
        leftovers = prepared - served
        percentage = leftovers / prepared * 100

        if percentage > 10:
            status = "Excessive"
            excessive_days += 1
        else:
            status = "Acceptable"

        print(
            day,
            "| Leftovers:", leftovers,
            "| Waste:", round(percentage, 2),
            "% |", status
        )

print("Days with excessive waste:", excessive_days)

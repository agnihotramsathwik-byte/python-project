def water_bill(consumption):
    if consumption < 0:
        return None

    first_slab = min(consumption, 10) * 5
    second_slab = min(max(consumption - 10, 0), 10) * 8
    third_slab = max(consumption - 20, 0) * 12

    total = first_slab + second_slab + third_slab + 50

    if consumption > 25:
        status = "Excessive usage"
    else:
        status = "Normal usage"

    return total, status


readings = [8, 16, 30]

print("WATER BILL REPORT")

for index, units in enumerate(readings, start=1):
    bill = water_bill(units)

    print("Household", index, "-", units, "kL")

    if bill is None:
        print("Invalid consumption")
    else:
        print("Bill: Rs.", bill[0], "|", bill[1])

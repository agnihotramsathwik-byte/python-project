shifts = [
    ("Anu", 9, 13),
    ("Ravi", 10, 14),
    ("Anu", 12, 16),
    ("Anu", 16, 18),
    ("Ravi", 15, 18)
]

print("EMPLOYEE SHIFT CONFLICT REPORT")

conflicts = 0

for i in range(len(shifts)):
    name1, start1, end1 = shifts[i]

    if start1 >= end1:
        print("Invalid shift:", shifts[i])
        continue

    for j in range(i + 1, len(shifts)):
        name2, start2, end2 = shifts[j]

        if (name1 == name2 and
                start1 < end2 and
                start2 < end1):

            print(
                name1, ":", start1, "-", end1,
                "overlaps", start2, "-", end2
            )

            conflicts += 1

print("Total conflicts:", conflicts)

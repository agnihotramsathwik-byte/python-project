def print_calendar(month, start_weekday, number_of_days):

    if start_weekday < 0 or start_weekday > 6:
        print("Invalid starting weekday")
        return

    if number_of_days < 28 or number_of_days > 31:
        print("Invalid number of days")
        return

    print("\n", month)
    print("Mon Tue Wed Thu Fri Sat Sun")

    print("    " * start_weekday, end="")

    for day in range(1, number_of_days + 1):
        print("{:>3}".format(day), end=" ")

        if (start_weekday + day) % 7 == 0:
            print()

    print()


print_calendar("APRIL 2026", 2, 30)

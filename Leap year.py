year = 2025

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Високосный год")
        else:
            print("Обычный год")
    else:
        print("Високосный год")
else:
    print("Обычный год")

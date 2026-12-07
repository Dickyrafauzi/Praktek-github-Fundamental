money = 10
day= 1

while money > 0:
    print("buying $1 Chocolate")
    if day == 7:
        print("Free Chocolate")
        day = day + 1
        continue
    money = money - 1
    day = day + 1
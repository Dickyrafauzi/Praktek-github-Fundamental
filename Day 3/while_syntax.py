money = 10
chocolate_stock = 5

while money > 0:
    print("buying $1 Chocolate")
    if chocolate_stock == 0:
        print("Chocolate is out of stock")
        break
    money = money - 1
    chocolate_stock = chocolate_stock - 1
item_name = input("Enter fruit name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

with open("invoice.txt", "w") as file:
    file.write(f"Item: {item_name}\n")
    file.write(f"Price: {price}\n")
    file.write(f"Quantity: {quantity}\n")

print("Data saved to invoice.txt")

with open("invoice.txt", "r") as file:
    content = file.read()
    print(content)

def get_total(list_of_prices, discount):
    total = sum(list_of_prices)
    total = total - (total * discount / 100)
    return total
prices = []
with open("invoice.txt", "r") as file:
    for line in file:
        if line.startswith("Price:"):
            price = float(line.split(":")[1])
            prices.append(price)

discount = 10

print("Prices:", prices)
print("Total after discount:", get_total(prices, discount))
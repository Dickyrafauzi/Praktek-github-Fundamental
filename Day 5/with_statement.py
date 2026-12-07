item_name = input("Enter fruit name: ")
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))

with open("invoice.txt", "w") as file:
    file.write(f"Item: {item_name}\n")
    file.write(f"Price: {price}\n")
    file.write(f"Quantity: {quantity}\n")

print("Data saved to invoice.txt")
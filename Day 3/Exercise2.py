total = 0
jumlah = 0
    
while True:
    num = int(input("Masukan angka : "))
    if num == 0:
        break    
    total += num
    jumlah += 1
if jumlah > 0:
    average = total / jumlah
    print(f"Average: {average}")
else:
    print("No numbers were entered.")
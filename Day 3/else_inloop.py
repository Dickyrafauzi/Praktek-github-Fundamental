attempt = 0

while attempt < 3:
    password = input("Enter your password: ")
    if password == "python":
        print("Authenticated")
        break
    else:
        print("Wrong password")
        attempt += 1
else:
    print("maximum attempts reached. Access locked.")
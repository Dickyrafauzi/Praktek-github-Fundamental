user_age = int(input("Masukan umur Anda: "))

if user_age >= 17:
    nik = input("Masukan NIK Anda: ")
    is_nik_valid = True  # Assume a function or logic to validate NIK
    if is_nik_valid:
    #send_application_form_by_email()
        print("Check ur email for the application form.")
    else:
        print("Your NIK is invalid.")
elif user_age == 16:
    print("You need ur parents permission to sign up.")
else:
    print("You are not eligible to sign up")
print("have a nice day!")
import string
import random

characters = list(string.ascii_letters + string.digits + "!£$%^&*()")

def generate_pass():
    pass_length = int(input("How long would you like your password to be? "))
    
    random.shuffle(characters)

    password = []

    for i in range(pass_length):
        password.append(random.choice(characters))

    random.shuffle(password)

    password = "".join(password)

    print(password)

option = input("Do you want to generate password? (Yes/No) : ")

if option.lower() == "yes":
    generate_pass()
elif option.lower() == "no":
    print("Program ended!")
    quit()
else:
    print("Invalid input, please input Yes/No. ")
    quit()
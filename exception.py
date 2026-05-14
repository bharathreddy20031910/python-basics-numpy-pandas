# exception.py
# This file demonstrates Python exception handling with try/except and raising errors.
# Exceptions are runtime events that change normal program flow when something goes wrong.
# Example:
#   try:
#       x = int(input("Enter a number: "))
#   except ValueError:
#       print("Please enter a valid integer")
#   else:
#       print("You entered", x)

# print("abc")
# print(1+5)
# try:
#     print(1+"2")
# except Exception as error:
#     print(error)
# else:
#     print("Sucess")
# print(2+3)
# print(10)
# try:
#     password=input("enter your password")
#     conform_password=input("enter your confirm password")

#     if (password!=conform_password):
#         raise Exception("both shd be same!")
    
#     print("welcome")

# except Exception as e:
#     print(e)


# pin = 1234
# bal = 15000
# cpin = int(input("Enter a PIN: "))


# if cpin != pin:
#     raise Exception("Enter Wrong Pin")
# else:
#     withdraw = int(input("Enter amount to withdraw: "))
#     if withdraw > bal:
#         raise Exception("insufficent Funds")
    

# print("balance is: ",bal - withdraw)


try:
    PIN = 1234
    CPIN = int(input("Enter a pin: "))

    if PIN != CPIN:
        print("Wrong pin")

        cons = int(input("Enter PIN again: "))

        if PIN != cons:
            raise Exception("Wrong PIN entered again")

        else:
            bal = 20000
            withdraw = int(input("Enter Amount to withdraw: "))

            if withdraw > bal:
                raise Exception("Insufficient Balance")

            else:
                print("Balance is", bal - withdraw)

    else:
        bal = 20000
        withdraw = int(input("Enter Amount to withdraw: "))

        if withdraw > bal:
            raise Exception("Insufficient Balance")

        else:
            print("Balance is", bal - withdraw)

except Exception as e:
    print(e)
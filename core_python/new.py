# balance=0

# while True:
#     print("\n---BANK MENU---")
#     print("1.Deposit")
#     print("2.withraw")
#     print("chek balance")
#     print("4.Exit")

#     choice =input("enter your choice:")

#     if choice=="1":
#         amount=int(input("enter amount to deposit:"))
#         balance=balance+amount
#         print("amount deposited!")

#     elif choice=="2":
#         amount=int(input("enter amount to withraw:"))
#         if amount >balance:
#             print("insufficient balance!")
#         else:
#             balance=balance-amount
#             print("amount withraw")
#     elif choice=="3":
#         print("current balance:",balance)
#     elif choice=="4":
#         print("thank you!")
#         break
#     else:
#         print("invalid choice")
                
id ="simp01"
import random
import string

length=int(input("enter password length:"))

characters=string.ascii_letters+string.digits+"@#$%"

password=""
for i in range(length):
    password+=random.choice(characters)

print("your password",password)
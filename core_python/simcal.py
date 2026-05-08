op = input("enter the operator:")
x= int(input("enter the first number:"))
y= int(input("enter the second number:")) 

if op == "+":
    print("the sum is",x+y)
elif op == "-":
    print("the difference is",x-y)
elif op == "*":
    print("the product is",x*y)
elif op == "/":
    if y!=0:
        print("the quotient is",x/y)
    else:
        print("error: division by zero is not allowed")
elif op == "%":
    if y!=0:
        print("the remainder is",x%y)
    else:
        print("error: division by zero is not allowed")
else:
    print("invalid operator")

n= int(input("enter the number"))
if n%5==0  and n%10==0:
    print(f"{n} is divisible by 5 and 10")
else:
    print(f"{n} is not divisible by 5 and 10")


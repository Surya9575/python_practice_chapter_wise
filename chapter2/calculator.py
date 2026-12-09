import math

a=int(input("Enter positive number:  "))
b=int(input("Enter positive number:  "))
operator=input("Enter symboll of operator like....+ - / *:   ")

if operator== '+':
    print(a+b)
elif operator== '-':
    print(a-b)
elif operator=='/':
    if a or b == '0':
        print("can't divide by zero")
    else:
        print(a/b)
elif operator== '*':
    print(a*b)
else:
    print("invelid number")        
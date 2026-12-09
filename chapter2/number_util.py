import math

number=int(input("Enter a positive number: "))

def prime(number):
    if number==1:
        return True
    if number==0:
        return False

    for i in range(2,int(number**0.5+1)):
        if number%2==0:
            print("NOT prime")
        else:
            print("Prime number")


# def factorial(number):
#     print(factorial(number))

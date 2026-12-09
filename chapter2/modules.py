
# # Create a module containing functions for addition, subtraction, multiplication, and division
# def add(a,b):
#     return a+b

# def sub(a,b):
#     return a-b

# def mul(a,b):
#     return a*b
# def devision(a,b):
#     if a>b :
#         return a/b
#     else:
#         return b/a



# # Create a module containing a function that checks whether a number is even or odd
# def even(a):
#     if a%2==0:
#        print("Even value")
#     else:
#        print("Odd value")    



# Create a module containing a function that checks whether a number is prime
# def prime(a):
#     if a==1:
#         return True
#     if a==0:
#         return False

#     for i in range(2,int(a**0.5)+1):
#         if i%2==0:
#             print("none prime")
#         else:
#             print("prime")



# Create a module containing a function to calculate the factorial of a number.
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)

    

# Import the math module and find the square root of a number    
# import math
# def squer(n):
#     return math.sqrt(n)
#     # return n**0.5



# Import the math module and calculate the factorial and power of a number
# import math
# def fact(n,a):
#     # print(math.factorial(n))
#     print(math.pow(n,a))



# Import the random module and generate a random number between 1 and 100
# import random
# randomNu=random.randint(0,101)
# print(randomNu)
    

# Use the random module to randomly select one iter from a list
# import random
# a=[10,20,30,40,50]
# randomNu=random.randint(0,len(a)-1)
# print(a[randomNu])

# a=[10,20,30,40,50]
# randomNu=random.choice(a)
# print(randomNu)


# Use the datetime module to print the current date and time
# from datetime import datetime
# # print(dir(time))
# print(datetime.now())



# Create a module with a function to find the maximum and minimum value in a list
# def maxmin():
#     li=[10,20,50,40,30]
#     minimum=min(li)
#     maximum=max(li)
#     print(minimum,maximum)
    

# maxmin()                    


# Create a module with a function to calculate the average of numbers in a list
# import math
# li=[10,20,50,40,30]
# avg=0
# for i in range(len(li)):
#     avg=avg+li[i]

# print(avg/len(li))


# Create a module containing a function to check whether a string is a palindrome
# def palindrome(str):
#     if str==str[::-1]:
#         print("Given string is a palindrome")
#     else:
#         print("String is not a palindrome")
   


# Create a module containing a function to count the vowels in a string
# str=input("Enter a string")
# vowels="aeiouAEIOU"
# count=0
# for i in str:
#     if i in vowels:
#         count+=1

# print(count)       


# by using function
# def countvowels(str):
#     Vowels="aeiouAEIOU"
#     count=0
#     for i in str:
#         if i in Vowels:
#             count+=1
#     return count

# str=input("Enter a string\n")
# print(countvowels(str) )     
            


# Create a module containing functions to calculate the area of a circle, rectangle, and triangle
# import math
# def calculateArea(a,b):
#     print("Area of circule\n", 3.14*a*a)
#     print("Area of tringle\n", (3*0.5/4)*a*a)
#     print("Area of rightangle\n", a*b)



# # Create a module containing student-related functions: total marks, percentage, and grade
# import math
# def studentMarks():
#     list=[]
#     #for stroring subjects marks 
#     for i in range(5):
#         marks=int(input("Enter you 5 subject marks :\n" ))
#         list.append(marks)

#     #for calculate percentage of all subject
#     percentage=sum(list)/5
#     print(percentage)

#     #for grade base on percentage
#     if 100>=percentage>=90:
#         print("Grade A+")
#     elif 90>=percentage>=75:
#         print("Grade A")
#     elif 75>=percentage>=60:
#         print("Grade B")
#     elif 60>=percentage>=33 :
#         print("Grade C")
#     else:
#         print("fail")    





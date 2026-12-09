# Write a program to create a login system that checks a username and password
# username=input("Enter your username: ")
# password=input("Enter your password: ")
# if username=="surya" and password=="1234":
#     print("You are login in system")
# else:
#     print("invalid username and password")


# Write a program to check whether a given number is a two-digit, three-digit, or other number
# num=int(input("Enter number: "))
# if num>=10 and num<100:
#     print("two-digit number: ")
# elif num>=100 and num<1000:
#     print("three-digit number: ")
# else:
#     print("other number")


#Write a program to calculate income tax using different income slabs
# salary=int(input("Enter your yearly income"))
# if salary<=500000:
#     print("NOT income tax apply")
# elif salary>=500001 and salary<=1000000:
#     print("Income tax: ",salary*0.10)
# elif salary>=1000001 and salary<=5000000:
#     print("Income tax: ", salary*0.15)
# else:
#     print("Income tax: ",salary*0.20)


# Write a program to determine whether a given date is valid
# import time
# date=input("Enter date: ")
# format="%d-%m-%y"
# if date==format:                       #Wrong answer
#     print("valid formate date")
# else:
#     print("Invalid formate date")


# Write a program to find the roots of a quadratic equation based on its discriminant.
# import math
# a=int(input("Enter a value: "))
# b=int(input("Enter b value: "))
# c=int(input("Enter c value: "))

# dis=b*b-4*a*c
# squar_ro=math.sqrt(abs(dis))

# if dis>0:
#     print("real root is : ",{-b+squar_ro}/2*a,{-b-squar_ro}/2*a)
# elif dis==0:
#     print("real root is : ",-b/2*a)
# else:
#     print("Complex Roots") 
#     print(- b / (2 * a)," + i", squar_ro / (2 * a)) 
#     print(- b / (2 * a)," - i", squar_ro / (2 * a))



# Write a program to calculate a student's result using marks in five subjects, including pass/fail status and grade
# dic={}
# n=int(input("Enter number of key value pairs: "))
# for _ in range(n):
#     key=input("Enter subject: ")
#     value=int(input("Enter subject marks: "))
#     dic.update({key:value})

# print(dic)
# value=list(dic.values())
# total=sum(value)
# percentage=total/5
# print("total marks out of 500: ",total)
# print("percentage: ",percentage,"%")

# if 100>=percentage and percentage>=90:
#     print("Grade A")
#     print("pass")
# elif 89>=percentage and percentage>=70:
#     print("Grade B")
#     print("pass")
# elif 69>=percentage and percentage>=50:
#     print("Grade C")
#     print("pass")
# elif 50>=percentage and percentage>=33:
#     print("Grade D")
#     print("pass")
# else:
#     print("Fail")


# # Write a program to determine the type of a triangle and check whether it is a right-angled triangle
# a=int(input("Enter value side of a "))
# b=int(input("Enter value side of b "))
# c=int(input("Enter value side of c "))

# if a*a+b*b==c*c or c*c+b*b==a*a or a*a+c*c==b*b:
#     print("Right-angled triange")
# elif a*a+b*b>c*c or c*c+b*b>a*a or a*a+c*c>b*b:     #wrong answer
#     print("acute angle")
# else:
#     print("obtuse angle")



# # Write a program to calculate parking charges based on the number of hours parked
# hours=int(input("Enter parking minutes"))
# parking_fee=0
# if hours<=10:
#     print("NO parking charges apply")
# elif hours>=11 and hours<60:
#     parking_fee+=10
# elif hours>=61 and hours<120:
#     parking_fee+=20
# else:
#     parking_fee+=100


# print(parking_fee,"$")


# Write a program to determine ticket prices based on age and whether the person is a student
# age=int(input("Enter passanger age: "))
# ticket=100
# if 1>=age and age>=10:
#     print("NO price apply")
# elif 11<=age and 18>age:
#     print("Half ticket",ticket/2)
# else:
#     print("full ticket",ticket)



# Write a program to build a menu-driven program for checking even/odd, positive/negative, and divisibility
# print("1.for checking even/odd")
# print("2.for checking positive/negative")
# print("3.for checking divisibility")

# choise=int(input("press number:  "))
# num=int(input("Enter a number: "))

# if choise==1:
#     if num%2==0:
#         print("Even number: ")
#     else:
#         print("Odd number")

# elif choise==2:
#     if num>0:
#         print("Positive")
#     else:
#         print("Nagetive")

# elif choise==3:
#     div=int(input("Enter divide by : "))
#     if num%div==0:
#         print(f"Divisible by {div}")
#     else:
#         print("NOT divisible")

# else:
#     print("Invalid Number")               




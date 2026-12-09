# Write a program to find the greatest of three numbers
# a=int(input("Enter a first number "))
# b=int(input("Enter a second number "))
# c=int(input("Enter a third number "))

# if a>= b and a>= c:
#     print("fist is greater", a)
# elif b>= a and b>= c:
#     print("second is greater",b)
# elif c>= a and c>= b:
#     print("third is greater",c)
# else:
#     print("invalid number")


# lis=[]
# for i in range(3):
#     a=int(input("Enter values"))
#     lis.append(a)

# print(lis)
# result=max(lis)
# print("maximum number is",result)


# # Write a program to assign grades based on marks
# 90 or above: A
# 75–89: B
# 60–74: C
# 33–59: D
# Below 33: Fail

# marks=int(input("Enter your marks: "))
# if 100>=marks and 90<=marks:
#     print("Grade A")
# elif 75<=marks and 89>=marks:
#     print("Grade B")
# elif 60<=marks and 74>=marks:
#     print("Grade C")
# elif 33<=marks and 59>=marks:
#     print("Grade D")
# else:
#     print("Fail") 


# Write a program to check whether a number is divisible by 2, 3, both, or neither
# num=int(input("Enter a value: "))
# if num%2==0 and num%3==0:
#     print("Divisible by both 2 and 3")
# else:
#     print("NOT divisible ")


# Write a program to create a simple calculator using if-elif-else
# a=int(input("Enter a number: "))
# b=int(input("Enter a number: "))
# operator=input("Enter a operatior like.....+-/* : ")

# if operator=="+":
#     print(a+b)
# elif operator=="-":
#     print(a-b)
# elif operator=="/":
#     if a==0 and b==0:
#         print("can't divide by zero")
#     else:
#         print(a/b)
# elif operator=="*":
#     print(a*b)
# else:
#     print("Invalid number")        


# Write a program to check whether a character is an uppercase letter, lowercase letter, digit, or special character
# value=input("Enter you choises like letter or digit or special characters: ")
# if value.isalpha():
#     if value.islower():
#        print("letters in lower characters", value)
#     else :
#        print("letter in upper characters",value)
# elif value.isdigit():
#     print("Digits value",value)
# elif value==" ":
#     print("Space value")
# else:
#     print("Special characters")


# Write a program to calculate a discount based on a shopping amount.
# price=int(input("Enter price of product"))
# discount=int(input("Enter discount"))

# final_pay=(price/100)*(100-discount)
# print("Final pay amount is: ",final_pay)


# Write a program to check whether three sides form a valid triangle
# a=[]
# for i in range(3):
#     value=int(input("Enter three value for triangle"))
#     a.append(value)

# print(a)
# if a[0]+a[1]>=a[2] and a[1]+a[2]>=a[0] and a[0]+a[2]>=a[1] :
#     print("valid for make a triangle")
# else:
#     print("Not valid sides for make tring")


# Write a program to check whether a triangle is equilateral, isosceles, or scalene
# a=[]
# for i in range(3):
#     value=int(input("Enter three side value of triangle: "))
#     a.append(value)

# print(a)
# if a[0]==a[1]==a[2]:
#     print("Equilateral triangle")   #Equilateral Triangle: A triangle is said to be equilateral triangle if all the sides are equal. If X, Y, Z are three sides of the triangle. Then, the triangle is equilateral only if X = Y = Z
# elif a[0]==a[1] or a[1]==a[2] or a[2]==a[0] :
#     print("Isosceles triangle")  #Isosceles Triangle: A triangle is said to be an isosceles triangle if any of its two sides are equal. If X, Y, Z are three sides of the triangle.Then, the triangle is isosceles if either X = Y or X = Z or Y = Z
# else:
#     print("Scalene triangle")  #Scalene Triangle: A triangle is said Scalene Triangle if none of its sides is equal.



# # Write a program to calculate electricity bills using different unit ranges
# If unit consumed <= 100 then cost per unit is Rs 3.46
# If unit consumed >= 101 and <= 300 then cost per unit is Rs 7.43
# If unit consumed >= 301 and <= 500 then cost per unit is Rs 10.32
# If unit consumed >= 501 then the cost per unit is Rs 11.71
# Line rent is Rs 1.45 per unit.
# Additional fixed Meter rent is Rs 100.
# The tax on the bill is 16 percent which can be taken as 0.16

# unit=int(input("Enter your electicity unit: "))
# if unit<=100:
#     print("your bill", unit*3.46)
# elif unit>=101 and unit<=300:
#     print("your bill", 346+(unit-100)*7.43)
# elif unit>=301 and unit<=500 :
#     print("your bill", 346+2229+(unit-300)*10.32)
# else:
#     print("your bill",346+2229+5160+(unit-500)*11.71)



# # Write a program to check whether a person is eligible for a loan based on age and salary
# age=int(input("Enter your age: "))
# salary=int(input("Enter your yearly income: "))
# if age>=18 and salary>=200000:
#     print("you are eligible for take loan")
# else:
#     print("you are NOT eligible for loan")




          
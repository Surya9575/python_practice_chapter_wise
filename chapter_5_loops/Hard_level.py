# Check whether a number is an Armstrong number
# import math
# num=input("Enter number to check given number is armstrong or not: ")
# lis=[]
# for i in num:
#      n=int(i)**3   
#      lis.append(n)
# total=sum(lis)
# print(total,num)
# if int(num)==total:
#      print("Given number is Armstrong number",num,"=",total)
# else:
#      print("NOT Armstrong number")


#second method:
# num=input("Enter any number: ")
# sum=int(num)
# a=0
# while sum>0:
#     rem=sum%10
#     a+=rem**len(num)
#     sum//=10

# if int(num)==int(a):
#     print("Armstrong Number",num,"",a)  
# else:
#     print("NOT Armstrong number",num,"!=",a)  


# Print all Armstrong numbers between 1 and 1000
# for i in range(1,1001):
#     num=int(i)
#     digit=len(str(i))
#     a=0
#     while num>0:
#         rem=num%10
#         a+=num**digit           #Wrong answer
#         num//=10

#     if num==a:
#         print(a,num)    



# Find the second-largest number in a list using loops
# import math
# n=int(input("Enter the length of list"))
# lis=[] 
# for i in range(1,n):
#     num=int(input("Enter positive value"))
#     lis.append(num)

# shor=sorted(lis)
# print(lis)
# # print(shor)
# print("First largest value: ",shor[-1])
# print("Second largest vlaue: ",shor[-2])


# Print a right-angled triangle star pattern
# ster_nu=int(input("Enter a number of star: "))
# for i in range(ster_nu+1):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()    


# Print an inverted triangle star pattern
# num=int(input("Enter a number: "))
# for i in range(num):
#     for j in range(i,num):
#          print("*",end=" ")
#     print()     


# Print a pyramid star pattern
# num=int(input("Enter a number"))
# for i in range(num):
#     for j in range(i,num):
#         print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     for e in range(i-1):
#         print("*",end=" ")
#     print()     


# Print the following number pattern
# 1
# 12
# 123
# 1234
# 12345
# num=int(input("Enter a number or row"))
# for i in range(num):
#     for j in range(i+1):
#         print(j+1,end=" ")
#     print()    


# Print the following pattern
# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *
# num=int(input("Enter number of rows"))
# for i in range(num-1):
#     for j in range(i+1):
#         print("*",end=" ")
    
#     print()
# for k in range(num):
#     for g in range(k,num):
#             print("*",end=" ")            
#     print()
 

# Find all pairs in a list whose sum equals a target number
# lis=[12,23,43,53,23,76,22,44,53,24]
# target=77
# pair=[]
# for i in range(len(lis)):
#     for j in range(i+1,len(lis)):
#         if lis[i] +lis[j]==77:
#             pair.append((lis[i],lis[j]))
# print(pair)
            

# Create a number-guessing game using a while loop
# guessing_num=int(input("Enter guessing number for your friend between 1 to 9: "))
# print("Only you have three chance to guess correct answer")
# guess_count=0
# guess_limit=3
# while guess_count<guess_limit:
#     choose_num=int(input("guess the one digit correct number: "))
#     guess_count+=1
#     if choose_num==guessing_num:
#         print("Congratulation YOU choose correct one")
#         break
# else:
#     print("you lose the game")



# # Print numbers from 1 to 20, skipping multiples of 3 using continue
# for i in range(1,21):
#     if i%3==0:
#         continue
#     else:
#         print(i)


# Stop printing when the loop reaches 7 using break
# for i in range(1,100):
#     if i==7:
#         break
#     else:
#         print(i)


# # Use pass inside a loop and observe what happens
# num=int(input("Enter a value: "))
# for i in range(num):
#     pass


# Print a multiplication table using nested loops
# num=int(input("Enter value for table"))
# for i in range(2,num):
#     for j in range(1,11):
#         print(i*j,end=" ")
#     print()    


# Print a 5 × 5 square of stars using nested loops
# num=int(input("Enter a value: "))
# for i in range(num):
#     for j in range(num):
#         print("*",end=" ")
#     print()    


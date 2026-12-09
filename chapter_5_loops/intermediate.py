# Reverse a number using a while loop
# num=int(input("Enter a number"))
# i=num
# while i>=0:
#     print(i)
#     i-=1


# Find the sum of digits of a number
# num=int(input("Enter you number: "))
# sum=0

# while num>0:
#     #input is 345
#     sum=sum+num%10   #remainder=5,4,3       #%-give you remainder
#     num//=10         #exact=34,3,0   updated       #// give you exact value without remainder

# print(sum)



# Check whether a number is a palindrome
# num=input("Enter a numberf: ")
# reverse_num=num[::-1]
# if num==reverse_num:
#     print("palindrome ")
# else:
#     print("NOT a palindrome")

# #Second method
# num=int(input("Enter a number: "))
# original=num
# reverse_num=0

# while num!=0:
#     digit=num%10
#     reverse_num=reverse_num*10+digit
#     num//=10

# if original==reverse_num:
#     print("palindrome number")
# else:
#     print("NOT palindrome")    


# Check whether a number is prime
# num=int(input("Enter  any number: "))
# count=0
# i=1
# while i<=num:
#     if num%i==0:
#         count+=1   
#     i+=1

# if count==2:
#     print("Prime Number")
# else:
#     print("NOT a prime number")


# # Print all prime numbers between 1 and 100
num=int(input("Enter a number"))
count=0
for i in range(1,num+1):
    for j in range(1,i+1):
        if i%j==0:
            count+=1

    if count==2:
        print(i)
    count=0    



# Print the Fibonacci series up to n terms
# num=int(input("Enter a number for fabonacci series: "))
# a,b=0,1
# for _ in range(num):
#     print(a)
#     a,b=b,a+b



# # Calculate the power of a number without using **
# num=int(input("Enter a number"))
# pow=int(input("Enter power"))
# total=1
# for i in range(pow):
#     total=total*num

# print(total)



# Find the greatest common divisor (GCD) of two numbers using a loop
# num1=int(input("Enter first number"))
# num2=int(input("Enter second number"))
# if num1>num2:
#     min=num2
# else:
#     min=num1

# for i in range(1,min+1):
#     if num1%i==0 and num2%i==0:
#         HCF=i

# print(HCF)


# # Count the vowels in a string using a loop
# str=input("Enter a word: ")
# vowel=0
# for i in str:
#     if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
#         vowel+=1
        
# print(vowel)            


# Find the sum of all even digits in a number
# num=int(input("Enter a number: "))
# total=0
# for i in range(num+1):
#     if i%2==0:
#       total+=i

# print(total)        



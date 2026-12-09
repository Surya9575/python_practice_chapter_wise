# Write a function to check whether a number is prime
# def prime(num):
#     if num<=1:
#         print("Enter greater than to 1 number")
#     else:
#         for i in range(2,int(num**0.5)+1):
#             if num%i==0:
#                 return "NOT a prime"
#             else:
#                 return "Prime Number"

# num=int(input("Enter a value : "))
# print(prime(num))


# Write a function to check whether a number is a palindrome
# def palindrom(num):
#     digit=num
#     reverse_num=0
#     while num!=0:
#         rem=num%10
#         reverse_num=reverse_num*10+ rem
#         num//=10

#     if digit==reverse_num:
#         print("Number is palindrome")
#     else:
#         print("NOT palindrome")

# num=int(input("Enter a value: "))
# palindrom(num)       


# Write a function to reverse a string
# def reverse(str):
#     print(str[::-1])

# str=input("Etner a string value: ")
# reverse(str)    


# Write a function to count vowels in a string
# def vowels_count(taxt):
#     count=0
#     for i in taxt:
#         if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
#             count+=1
                
#     print(f"{count} vowels in {str}")        

# taxt=input("Enter a string : ")
# vowels_count(taxt)            


# Write a function to calculate the sum of digits of a number
# def sum_digits(num):
#     digit_sum=0
#     original=num
#     while num!=0:
#         rem=num%10
#         digit_sum=digit_sum+rem
#         num//=10

#     print(f"{original} sum of digit is := {digit_sum}")   

# num=int(input("Enter a positive number value: "))
# sum_digits(num)



# Write a function to find the greatest of three numbers
# def greatest():
#     lis=[]
#     for i in range(3):
#         num=int(input("Enter a value"))
#         lis.append(num)

#     maximum=max(lis)
#     print(f"{lis} greatest value is:={maximum}")

# greatest()


# # Write a function to generate the Fibonacci series up to n terms
# def fiboncci(num):
#     if num<=1:
#         return num
#     else:
#         return fiboncci(num-1)+fiboncci(num-2)

# num=int(input("Enter a value: "))
# for i in range(num):
#     print(fiboncci(i),end=" ") 



# Write a function to calculate the power of a number without using **
# def power(pow,number):
#     total=1
#     for i in range(pow):
#         total=total*number

#     print(f"{pow} power of {number} is : {total}")    

# number=int(input("Enter a value: "))
# pow=int(input("Enter a power of value: "))
# power(pow,number)
        

# Write a function to find the GCD of two numbers
# def GCD(a,b):
#     if a>=b:
#         min=b
#     else:
#         min=a
#     greater=[]  
#     for i in range(2,min+1):
#         if a%i==0 and b%i==0:
#             greater.append(i)
#     return max(greater)

# a=int(input("Enter a first value: "))        
# b=int(input("Enter a second value: "))
# result=GCD(a,b)
# print(result)        


# Write a function to find the second-largest number in a list
# def second_large():
#     lis=[]
#     for i in range(5):
#         num=int(input("Enter 5 valuef: "))
#         lis.append(num)

#     max=0
#     max_2=0
#     for j in lis:
#         if j>max:
#             max=j
#             max_2=max
#         elif j>max_2 and j!=max:
#             max_2=j    
#     return max_2

# result=second_large()
# print(result)



# #Second method
# def second_large():
#     lis=[]
#     for i in range(5):
#         num=int(input("Enter 5 values: "))
#         lis.append(num)

#     short=sorted(lis)
#     print(f"first max value: {short[-1]} second max value: {short[-2]}")

# second_large()    
            




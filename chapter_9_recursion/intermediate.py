# Find the sum of digits of a number using recursion.
# Example: 1234 → 10

# def sum_of_digit(digit,sum=0):
#     if digit==0:
#         return sum

#     rem=digit%10 
#     sum+=rem
#     return sum_of_digit(digit//10,sum)

# print(sum_of_digit(digit=2345))



# Count the number of digits in an integer using recursion
# Example: 12345 → 5

# def count_num(digit,count=0):
#     if digit==0:
#         return count

#     count+=1
#     return count_num(digit//10,count)

# print(count_num(digit=12345))
     


# Reverse a number using recursion
# Example: 1234 → 4321

# def reverse_num(digit,rev_value=0):
#     if digit==0:
#         return rev_value

#     rem=digit%10
#     rev_value=rev_value*10+rem
#     return reverse_num(digit//10,rev_value)

# print(reverse_num(digit=1234))
     


# Check whether a number is a palindrome using recursion
# Example: 121 → Palindrome

# def palindrome(digit,original=None,rev_value=0):
#     if original is None:
#         original=digit
#     if digit==0:
#         return original==rev_value
        
#     rem=digit%10
#     rev_value=rev_value*10+rem
#     return palindrome(digit//10,original, rev_value)

# print(palindrome(digit=121))    #true
# print(palindrome(digit=101))       #true
# print(palindrome(digit=120))    #false



# Find the GCD of two numbers using recursion
# def GCD(min,max):
#     if max==0:
#         return min

#     return GCD(max,min%max)

# print("GCD", GCD(12,36))



# Find the LCM of two numbers using a recursive GCD function
# import math
# def GCD(min,max):
#     if max==0:
#         return min

#     return GCD(max,min%max)

# min=int(input("Enter min value:-"))
# max=int(input("Enter max value:-"))
# result=GCD(min,max)
# print("LCM", (min*max)/result)



# Generate the Fibonacci series up to N terms using recursion
# def fibonacci(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)

# n=int(input("Enter size of series :-"))
# for i in range(n):
#     print(fibonacci(i),end=" ")    
    


# Find the Nth Fibonacci number using recursion
# def fibonacci(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)

# n=int(input("Enter size of series :-"))
# print(fibonacci(n))



# Convert a decimal number into binary using recursion.
# Example: 10 → 1010

# def binary(n):
#     if n>1:
#        binary(n//2)

#     print(n%2,end=" ")

# n=int(input("Enter positive decimal number:-"))
# binary(n)        



# Multiply two numbers using recursion without using the * operator
# def without_multi(a,b):
#     if b==1:
#         return a
#     return a+without_multi(a,b-1)

# a=int(input("Enter number:-"))
# b=int(input("Enter number multiply by:-"))
# print(without_multi(a,b))










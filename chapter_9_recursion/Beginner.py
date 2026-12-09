# Write a recursive function to print numbers from 1 to N
# def number(start,target):
#     if start==target:
#         return
#     print(start)
#     number(start+1,target)
# number(1,100)    



# Write a recursive function to print numbers from N to 1
# def number(n):
#     if n==0:
#         return
#     print(n)
#     number(n-1)

# n=int(input("Enter any number:-"))
# number(n)        



# Find the sum of natural numbers from 1 to N using recursion
# def sumOfnatural(start,target,total=0):
#     if start>target:
#         return total
    
#     total+=start
#     return sumOfnatural(start+1,target,total)
# print(sumOfnatural(1,10))



# Find the factorial of a number using recursion
# def factorial(n):
#     if n==0 or n==1:
#         return 1
    
#     return n*factorial(n-1)
# print(factorial(5))




# Find the sum of all elements in a list using recursion
# def list_recursion(n,lis,total=0):
#     if n>=len(lis):
#         return total
#     total+=lis[n]
#     return list_recursion(n+1,lis,total)

# lis=[1,2,3,4,5]
# print(list_recursion(0,lis))                     



# Find the length of a list using recursion without len()
# def find_length_lis(n,lis,count=0):
#     if n>=len(lis):
#         return count
#     count+=1
#     return find_length_lis(n+1,lis,count)

# lis=[13,4,5,7,8]
# print(find_length_lis(0,lis))


# Completely remove len() function
# def find_length_lis(lis,count=0):
#     if not lis:
#         return count
#     count+=1
#     return find_length_lis(lis[1:],count)

# lis=[1,2,3,4,5,6,3,6]
# print(find_length_lis(lis))



# Find the largest element in a list using recursion
# def largest(n,lis,max=0):
#     if n>=len(lis):
#         return max
#     if lis[n]>max:
#         max=lis[n]

#     return largest(n+1,lis,max)

# lis=[1,2,3,52,4,6]
# print(largest(0,lis))    



# Find the smallest element in a list using recursion
# def smallest(n,lis,small):
#     if n>=len(lis):
#         return small
#     if lis[n]<small:
#         small=lis[n]

#     return smallest(n+1,lis,small)

# lis=[4,2,1,3,5,0]
# print(smallest(0,lis,lis[0]))    



# Calculate \(a^b\) (power of a number) using recursion without **.
# def calculate_pow(value,pow,total=1):
#     if pow==0:
#         return total
#     total*=value
#     return calculate_pow(value,pow-1,total)

# print(calculate_pow(2,3))
    


# # Print all even numbers from 1 to N using recursion
# def even_num(n,start=1):
#     if start>n:
#         return
#     if start%2==0:
#         print(start)
#     return even_num(n,start+1)
# even_num(10)    









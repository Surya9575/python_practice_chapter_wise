# Write a function to check whether a number is an Armstrong number
# def armstrong(num):
#     original=num
#     total=0
#     while num!=0:
#         rem=num%10
#         total=total+rem**len(str(original))
#         num//=10
#     return total    

# num=int(input("Enter a number to check whether is armstrong vlaue or not:  "))
# result=armstrong(num)
# if result==num:
#     print(f"{num} is equal to {result} so Armstrong value")
# else:
#     print("NOT armstrong value")        
    


# Write a function to return all prime numbers between 1 and 100
# def prime():
#     lis=[]
#     count=0
#     for i in range(1,101):
#         for j in range(1,i+1):
#             if i%j==0:
#                 count+=1

#         if count==2:
#             lis.append(i)
#         count=0

#     print(lis)

# prime()



# Write a function to remove duplicate elements form a list
# def remove_dub():
#     lis=[]
#     for i in range(5):
#         num=int(input("Enter 5 value: "))
#         lis.append(num)
#     remove_dublicate_vlaue=set(lis)
#     print(lis)
#     print(remove_dublicate_vlaue)

# remove_dub()


# Write a function to find common elements between two lists.
# def common():
#     lis_1=[12,23,34,45,23]
#     lis_2=[45,23,54,64,12]
#     common_lis=[]
#     if len(lis_1)==len(lis_2):
#         for i in lis_1:
#             for j in lis_2:
#                 if i==j:
#                     common_lis.append(i)
#     print(common_lis)

# common()


# Write a function to check whether two strings are anagrams
# def anagrams():
#     str_1=input("Enter first word: ")
#     str_2=input("Enter second word: ")
#     if sorted(str_1)==sorted(str_2):
#         print(f"{str_1} and {str_2} both are angrams string")
#     else:
#         print("NOT anagrams string")

# anagrams()



# Write a function to count the frequency of each element in a list.
# from collections import Counter
# def frequency():
#     lis=[12,23,34,45,23,12,12,7,43,21,63,431,42,43]
#     return Counter(lis)

# print(frequency())


#Second method
# def frequeancy():
#     lis=[12,23,34,45,23,12,12,7,43,21,63,431,42,43]
#     dic={}
#     for i in lis: 
#         dic[i]=dic.get(i,0)+1
#     return dic    

# print(frequeancy())



# Write a function to sort a list without using the built-in sort() method

# #boble short method
# def sort_list():
#     lis=[45, 12, 89, 3, 21, 7]
#     n=len(lis)
#     for i in range(n):
#         for j in range(0,n-i-1):
#             if lis[j]>lis[j+1]:
#                 lis[j],lis[j+1]=lis[j+1],lis[j]
#     return lis

# print(sort_list())            
    


# Write a function to find the sum of all elements in a nested list
# def sum_all_ele():
#     lis=[45, 12, 89, 3, 21, 7]
#     total=0
#     for i in lis:
#         total+=i
#     return total

# print(sum_all_ele())    



# Write a recursive function to calculate factorial
# def factorial(num):
#     if num==1:
#         return 1
#     if num==0:
#         return 1
#     else:
#         return num*factorial(num-1)

# num=int(input("Enter a value: "))
# print(factorial(num))    



# Write a recursive function to find the nth Fibonacci number
# def fibonacci(num):
#     a=0
#     b=1
#     if num==1:
#         print(a)
        
#     else:
#         print(a)
#         print(b)

#         for i in range(2,num):
#             c=a+b
#             print(c,end=" ")
#             a=b
#             b=c

# num=int(input("Enter a fibonacci number: "))
# fibonacci(num)


# # Write a function using default arguments to calculate the area of a rectangle
# def cal_rectangle(a=5,b=6): #default values
#     return a*b

# result=cal_rectangle(10,20)
# print(result)


# Write a function using keyword arguments to display student information (name, age, course)
# def student_info():
#     student={"name":"surya",
#              "age":23,
#              "course": "MCA"}
#     return student
# result=student_info()
# print(result)


# Write a function using *args to calculate the sum of multiple numbers
# def cal_sum(*num):
#     total=0
#     for i in num:
#         total+=i

#     return total

# result=cal_sum(12,23,23,21)
# print(result)    



# Write a function using **kwargs to display employee details
# def emp_detail(**details):
#     print(details)

# print(emp_detail(name="surya",age=23,course="MCA"))    



# Write a lambda function to find the square of a number
# square=lambda x: x*x
# num=int(input("Enter a number: "))
# print(square(num))



















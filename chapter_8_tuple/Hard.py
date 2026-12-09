# Sort a tuple in ascending order without using sort()
# tup=(6,4,3,7,9,4,2,1,5)
# lis=list(tup)
# for i in range(len(tup)):
#     for j in range(0,len(tup)-1-i):
#         if lis[j]>=lis[j+1]:
#             lis[j],lis[j+1]=lis[j+1],lis[j]

# print(tuple(lis))            


# Sort a tuple in descending order without using sort()
# tup=(6,4,3,7,9,4,2,1,5)
# lis=list(tup)
# for i in range(len(tup)):
#     for j in range(0,len(tup)-1-i):
#         if lis[j]<=lis[j+1]:
#             lis[j],lis[j+1]=lis[j+1],lis[j]

# print(tuple(lis))                




# Find all pairs of elements whose sum equals a target value
# tup=(6,4,3,7,9,4,2,1,5)
# target=12
# lis=list(tup)
# pair=[]
# for i in range(len(lis)):
#     for j in range(i+1,len(lis)):
#         if lis[i]+lis[j]==target:
#             pair.append((lis[i],lis[j]))
# print(pair)            



# Find the missing number from a tuple containing numbers from 1 to n
# tup=(1,2,3,4,5,7,8,9)
# n=9
# lis=list(tup)
# sum_lis=sum(lis)
# actu_sum=n*(n+1)/2
# print(f"Missing number in list is:-{actu_sum-sum_lis} ")



# Check whether a tuple is a palindrome
# lis=[]
# for i in range(1,5):
#     num=int(input(f"Enter {i} value :-"))
#     lis.append(num)
# if lis==lis[::-1]:
#     print("Palindrome ")
# else:
#     print("NOT palindrome")    



# Find the union of two tuples without using set()
# tup_1=(1,2,3,4,5)
# tup_2=(4,5,6,7,8)
# union=[]
# for i in tup_1:
#     if i not in union:
#         union.append(i)
# for j in tup_2:
#     if j not in union:
#         union.append(j)
# print(tuple(union))                



# Find the intersection of two tuples without using set()
# tup_1=(1,2,3,4,5)
# tup_2=(4,5,6,7,8)
# intersection=[]
# for i in tup_1:
#     for j in tup_2:
#         if i==j:
#             intersection.append(i)
# print(intersection)            




# Find the frequency of every element in a tuple using a dictionary
# tup=(1,2,4,54,6,6,4,3,2,5,7,73,2)
# frequency={}
# for i in tup:
#     if i in frequency:
#         frequency[i]+=1
#     else:
#         frequency[i]=1
# print(frequency)        



# # Find the third-largest distinct element in a tuple
# tup=(1,2,6,4,3,8,5,3,9)
# max=0
# sec_max=0
# third_max=0
# for i in tup:
#     if i>=max:
#         third_max=sec_max
#         sec_max=max
#         max=i

# print(f"first max value:-{max} second:-{sec_max} third:-{third_max}")



# Rotate a tuple to the left by one position
# tup=(1,2,3,4,5,6,7)
# lis=list(tup)
# n=int(input("Enter particular position to rotate the tuple:-"))
# new_lis=lis[-n:]+lis[:-n]
# print(tuple(new_lis))








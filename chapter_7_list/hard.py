# Sort a list in ascending order without using sort()
# lis=[6,4,2,2,7,1,3]
# for i in range(len(lis)-1):
#     for j in range(0,len(lis)-i-1):
#         if lis[j]>lis[j+1]:
#             lis[j],lis[j+1]=lis[j+1],lis[j]
# print(lis)            


# Sort a list in descending order without using sort()
# lis=[6,4,2,2,7,1,3]
# for i in range(len(lis)-1):
#     for j in range(0,len(lis)-i-1):
#         if lis[j]<lis[j+1]:
#             lis[j],lis[j+1]=lis[j+1],lis[j]
# print(lis) 


# # Find all pairs in a list whose sum equals a given target
# lis=[6,4,2,2,7,1,3]
# target=10
# pair=[]
# for i in range(len(lis)):
#      for j in range(i):
#           if lis[i]+lis[j]==target:
#                pair.append((lis[i],lis[j]))
# print(pair)




# Find the missing number in a list containing numbers from 1 to n
# lis=[1,2,3,4,5,6,7,8,9,10,11,12,14]
# for i in range(len(lis)):
#     if i+1==lis[i]:
#         print("exist")                   #Wrong answer
#     else:
#         print(i+1,"NOT exist")
        

#second METHOD
# lis=[1,2,3,4,5,7,8,9,10,11,12,13,14,15,16]
# n=16
# by_maths_sum=n*(n+1)//2
# acual_sum=sum(lis)
# missind_value=by_maths_sum-acual_sum
# print(f"Missing value in list is :{abs(missind_value)}")
               


# Move all zeros to the end of a list without changing the order of other elements
# lis=[1,2,0,9,0,3,4]
# zero=[]
# non_zero=[]
# for i in lis:
#     if i==0:
#         zero.append(i)
#     else:
#         non_zero.append(i)
# new_lis=non_zero+zero
# print(new_lis)        


# Find the intersection of two lists without using set()
# lis_1=[1,3,5,6,7,8]
# lis_2=[3,5,6,8,9]
# intersection=[]
# for i in lis_1:
#     for j in lis_2:
#         if i==j:
#             intersection.append(i)
# print(intersection)            



# # Find the union of two lists without using set()
# lis_1=[1,3,5,6,7,8]
# lis_2=[3,5,6,8,9]
# union=[]
# for i in lis_1:
#     if i not in union:
#         union.append(i)

# for j in lis_2:
#     if j not in union:
#         union.append(j)

# print(union)



# Check whether a list is a palindrome
# lis=[1,2,3,2,5,1]
# rev_lis=lis[::-1]
# if lis==rev_lis:
#     print("list is a palindrome: ")
# else:
#     print("list is NOT palindrome")


# Find the maximum difference between two elements in a list
# lis=[4,5,8,9,3,6]
# diff=[]
# for i in range(len(lis)-1):
#    d=lis[i]-lis[i+1]
#    diff.append(d)

# max_diff=abs(max(diff))
# print(max_diff)



# Find the third-largest distinct element in a list
# lis=[3,6,8,4,7,9,4]
# first_large=0
# second_large=0
# third=0
# for i in range(len(lis)-1):
#     if lis[i]>=first_large:
#         third=second_large
#         second_large=first_large
#         first_large=lis[i]
#     elif lis[i]>=second_large:
#         third=second_large
#         second_large=lis[i]
#     elif lis[i]>third:
#         third=lis[i]
        
# print(f"first {first_large} second {second_large} third {third}")




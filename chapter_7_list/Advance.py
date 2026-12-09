# Flatten a nested list into a single list.
# numbers = [1, [2, 3], [4, 5]]
# # Output: [1, 2, 3, 4, 5]

# num=[1, [2, 3], [4, 5]]
# result=[]
# for i in num:
#     if isinstance(i,list):
#         for j in i:
#             result.append(j)
#     else:
#         result.append(i)
# print(result)


# numbers = [1, [2, 3], [4, [5, 6]], 7]
# def flatten(lis):
#     result=[]
#     for i in lis:
#         if isinstance(i,list):
#             result.extend(flatten(i))
            
#         else:
#            result.append(i)                
#     return result 

# print(flatten(numbers))           



# Find the sublist with the maximum sum.
# lis=[-2, 1, -3, 4, -1, 2, 1, -5, 4]
# max_sum=lis[0]
# current_sum=lis[0]

# for i in range(1,len(lis)):
#     if lis[i]>current_sum+lis[i]:
#         current_sum=lis[i]
#     else:
#         current_sum+=lis[i]

#     if current_sum>max_sum:
#         max_sum=current_sum

# print(max_sum)



# Find all duplicate elements in a list
# lis=[1,3,7,8,2,1,3,7]
# count=0
# for i in range(len(lis)):
#     for j in range(i+1,len(lis)):
#         if lis[i]==lis[j]:
#             count+=1

#     if count>0:
#         print(f"Number {lis[i]} appearing {count} times")
#     count=0    



# Remove all occurrences of a particular element from a list
# The input list is [1, 1, 2, 3, 4, 5, 1, 2] and the item to be removed is 1. 
# After removing the item, the output list is [2, 3, 4, 5, 2]

# lis=[1, 1, 2, 3, 4, 5, 1, 2]
# remove_task=1
# i=0
# while i<(len(lis)):
#     if remove_task==lis[i]:
#         lis.remove(lis[i])
#     else:
#         i+=1    

# print(lis)



# Split a list into two equal parts
# lis=[1, 1, 2, 3, 4, 5, 1, 2]
# lis_1=[]
# lis_2=[]
# for i in range(len(lis)):
#     if i == len(lis)//2:
#         for j in range(i,len(lis)):
#               lis_1.append(lis[j])
#         break
#     else:
#         lis_2.append(lis[i])

# print(f"{lis} part of lis_1 : {lis_1} and list_2 : {lis_2}")



# # Find the longest consecutive sequence in a list.
# Input: 
# [1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21]
# Output: 
# [13, 14, 15, 16]
# Explanation : 
# Original list = [1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21] 
# Calculated list = [13, 14, 15, 16, 16, ] 
# Unique elements = [13, 14, 15, 16, ]

# lis=[1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21]
# con_lis=[]
# lon_lis=[]
# for i in range(len(lis)):
#     if lis[i]<lis[i+1]:
#         con_lis.append(lis[i])
                                              # NOT correct approach but its works
#     if len(con_lis)>len(lon_lis):
#         lon_lis=con_lis.copy()
#         con_lis.clear()

# print(lon_lis)
# print(set(lon_lis))


# # BEST approach
# lis=[1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21]
# con_lis=[lis[0]]
# lon_lis=[]

# for i in range(1,len(lis)):
#     if i not in con_lis:
#         con_lis.append(lis[i])

#     elif lis[i]==con_lis[-1]+1:
#         con_lis.append(lis[i])
#     else:
#         if len(con_lis)>len(lon_lis):
#             lon_lis=con_lis.copy()

#         con_lis=[lis[i]]    

# print(lon_lis)



# Find the product of all elements without using math.prod()
# lis=[1,2,3,4,5,6]
# pro_lis=lis[0]
# for i in range(1,len(lis)):
#     pro_lis=pro_lis*lis[i]

# print(pro_lis)



# Find the elements that appear exactly once in a list 
# lis=[1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21]
# # res=(set(lis))
# # res=list(dict.fromkeys(lis))
# print(res)



# # Find the maximum sum of a contiguous subarray
# lis=[1, 2, 3, 5, 6, 6, 7, 9, 10, 11, 13, 14, 15, 16, 16, 17, 18, 20, 21]
# con_lis=[lis[0]]
# lon_lis=[]
# total=0
# for i in range(1,len(lis)):
#     if i not in con_lis:
#         con_lis.append(lis[i])
#     elif lis[i]==con_lis[-1]+1:
#         con_lis.append(lis[i])
#     else:
#         if len(con_lis)>len(lon_lis):
#             lon_lis=con_lis.copy()
#             total=sum(con_lis)
#         con_lis=[lis[i]]

# print(f"longest contigueous sublist is {lon_lis} and sum is {total}")            




# Implement a stack using a Python list with push, pop, and display operations
# lis=[]
# for i in range(5):
#     put=int(input("Push the elements in stack: "))
#     lis.append(put)

# print(lis)
# lis.pop()
# lis.pop()
# print(lis)







    
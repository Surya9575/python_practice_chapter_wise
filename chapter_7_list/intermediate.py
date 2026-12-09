# Remove duplicate elements from a list without using set()
# lis=[1,2,4,6,2,1]
# new_lis=[]
# for i in lis:
#     if i not in new_lis:
#         new_lis.append(i)
# print(new_lis)        


# # Find the second-largest element in a list
# lis=[]
# for i in range(5):
#     num=int(input("Enter 5 values in list: "))
#     lis.append(num)

# print(lis)
# largest=0
# sec_large=0
# for i in lis:
#     if largest<=i:
#         sec_large=largest
#         largest=i
#     elif i>sec_large and i !=largest:
#         sec_large=i

# print(f"largest value in lis {largest} and second largest:{sec_large}")    



# # Find the second-smallest element in a list
# lis=[]
# for i in range(5):
#     num=int(input("Etner 5 values in list: "))
#     lis.append(num)

# smallest=float('inf')
# sec_small=float('inf')
# print(lis)
# for i in lis:
#     if i<smallest:
#         sec_small=smallest
#         smallest=i
#     elif i<sec_small and i !=smallest:
#         sec_small=i

# print(f"smallest: {smallest} and second smallest: {sec_small}")



# # Separate even and odd numbers into two different lists
# lis=[]
# for i in range(5):
#     num=int(input("Enter 5 values in list: "))
#     lis.append(num)
# print(lis)
# odd=[]
# even=[]
# for i in lis:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)

# print(f"Even list: {even} and Odd list: {odd}")



# Create a new list containing the squares of all elements
# lis=[12,32,2,4,6]
# seq_lis=[]
# for i in lis:
#     seq_lis.append(i**2)
# print(f"Normal list: {lis} and squares of list: {seq_lis}")    



# Find the frequency of each element in a list
# lis=[12,32,2,4,6,2,5,4,2]
# dic={}
# for i in lis:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1

# print(dic)


# Find common elements between two lists
# lis_1=[1,2,3,4,5,6,7]
# lis_2=[2,4,6,8,3,1]
# common=[]
# for i in lis_1:
#     for j in lis_2:
#         if i==j:
#             common.append(i)

# print(common)



# # Merge two lists without using the + operato
# lis_1=[1,2,3,4,5]
# lis_2=[6,7,8,9,0] 
# marge=[]
# # for i in lis_1:
# #     marge.append(i)
# # for i in lis_2:
# #     marge.append(i)    
# # print(marge)      
    

# #second approach
# marge.extend(lis_2)         #append()--Adds an entire list as one element	 #extend()--Adds individual elements of a list
# marge.extend(lis_1)         
# print(marge)    



# Rotate a list to the left by one position
# lis=[1,2,3,4,5,6,7]
# n=int(input("Enter a rotete position:-"))
# new_lis=lis[-n:]+lis[:-n]
# print(new_lis)

# from collections import deque
# lis=[1,2,3,4,5,6,7]
# d=deque(lis)                  #convert list into deque
# d.rotate(2)                   #rotate with right position
# new_list=list(d)               #convert back to list   
# print(new_list)




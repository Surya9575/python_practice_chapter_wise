# Count how many times a particular element appears in a tuple
# tup=(2,5,2,5,7,8,90,5,6,4,3,1)
# count=0
# for i in range(len(tup)):
#     for j in range(len(tup)):
#         if tup[i]==tup[j]:
#             count+=1
                                                   #WORNG APPROACH
#     if count>0:
#         print(f"{tup[i]} is appears  {count} times") 
        
#     count=0


# tup=(2,5,2,5,7,8,90,5,6,4,3,1)
# for i in tup:
#     print(f"Element={i} is appear in tuple {tup.count(i)}")



# tup=(2,5,2,5,7,8,90,5,6,4,3,1)
# frequency={}
# for i in tup:
#     if i in frequency:
#         frequency[i]+=1
#     else:
#         frequency[i]=1

# print(frequency)



# Find the index of an element without using index()
# tup=(2,5,2,5,7,8,90,5,6,4,3,1)
# index=int(input("Enter a index value:-"))
# if 0<=index<=len(tup)-1:
#     print(f"chosen by user:-{index} value and index value:-{tup[index]}")
# else:
#     print("chosen by user inpute is out of range of index")



# Convert a list into a tuple
# lis=[2,5,2,5,7,8,90,5,6,4,3,1]
# print(type(lis))
# tup=tuple(lis)
# print(type(tup))



# # Convert a tuple into a list
# tup=(2,5,2,5,7,8,90,5,6,4,3,1)
# print(type(tup))
# lis=list(tup)
# print(type(lis))



# # Concatenate two tuples without using the + operator
# tup_1=(1,2,3,4,5)
# tup_2=(6,7,8,9)
# # print(tup_1+tup_2)    
# result=()
# for i in tup_1:
#     result+=(i,)
# for i in tup_2:
#     result+=(i,)
# print(result)    


# Second Approarch
# result=(*tup_1,*tup_2)
# print(result)



# Repeat a tuple three times without using the * operator.
# tup=(1,2,3,4)
# result=()
# for i in range(3):
#     for j in tup:
#         result+=(j,)
# print(result)     



# Remove duplicate elements from a tuple
# tup=(1,2,3,4,5,3,2,1,5,8,5,8,9)
# result=()
# for i in tup:
#     if i not in result:
#         result+=(i,)
# print(result)        



# Find common elements between two tuples.
# tup_1=(1,2,3,4,5,6)
# tup_2=(3,4,8,2,4,9)
# result=()
# for i in tup_1:
#     for j in tup_2:
#         if i==j:
#             result+=(i,)
# print(result)            



# # Find the second-largest distinct element in a tuple.
# tup=(1,5,3,2,7,8,2)
# max=0
# sex_max=0
# for i in tup:
#     if i>=max:
#         sex_max=max
#         max=i
# print(f"largest element in tuple is:-{max} and second one is:-{sex_max}")        



# Separate even and odd elements into two different tuples.
# tup=(1,2,3,4,5,6,7,7,8,9)
# even_tup=()
# odd_tup=()
# for i in tup:
#     if i%2==0:
#         even_tup+=(i,)
#     else:
#         odd_tup+=(i,)

# print(f"In tuple {tup} EVEN tuple:-{even_tup} and ODD tuple:-{odd_tup}")        






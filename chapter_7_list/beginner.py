# # Create a list of 5 numbers and print all elements
# lis=[1,2,3,4,5]
# print((lis))

# Find the length of a list without using the len() function
# length=0
# for i in lis:
#     length+=1

# print(length)


# Find the sum of all elements in a list without using sum()
# total=0
# for i in lis:
#     total+=i

# print(total)


# Find the largest element in a list without using max()
# highest=0
# for i in lis:
#     if highest<=i:
#         highest=i
# print(f"max value in list is {highest}")        


# Find the smallest element in a list without using min()
# smallest=lis[0]
# for i in lis:
#     if smallest>=i:
#         smallest=i
# print(f"Smallest value in list is : {smallest}")


# Count the even and odd numbers in a list
# even=0
# odd=0
# for i in lis:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(f"even value:-{even} and odd value:-{odd}")        



# # Print all elements of a list using a for loop
# for i in lis:
#     print(i,end=" ")


# # Print all elements of a list in reverse order without using reverse()
# rev=lis[::-1]
# for i in rev:
#     print(i,end=" ")


# Using by loop
lis=[1,2,3,4,5]
# rev=[]
# for i in range(len(lis)-1,-1,-1):
#     rev.append(lis[i])
# print(f"Reverse list element using loop is :- {rev}")    



# Check whether a given element exists in a list
# num=int(input("Enter any number:- "))
# for i in lis:
#     if num==i:
#         print(f"Element is exits:-{num} in list")
#         break
# else:
#     print("Not exits")
    

# Calculate the average of all elements in a list
# total=0
# for i in lis:
#     total+=i
# print(f"Average of element in list: {total/len(lis)}")        



# . Create a nested tuple and print all its elements using nested loops
# data = ((1, 2), (3, 4), (5, 6))
# for i in data:
#     if isinstance(i,tuple):
#         for j in i:
#             print(j)



# Flatten a nested tuple into a single tuple
# (1, (2, 3), (4, 5))
# Output: (1, 2, 3, 4, 5)

# data=(1, (2, 3), (4, 5))
# lis=list(data)
# result=[]
# for i in lis:
#     if isinstance(i,tuple):
#         for j in i:
#              result.append(j)
#     else:
#         result.append(i)

# print(tuple(result))



# Find the tuple containing the maximum sum from a nested tuple
# data = ((1, 2), (10, 20), (3, 4))
# # Output: (10, 20)

# data = ((1, 2), (10, 20), (3, 4))
# max=0
# result=()
# for i in data:
#    if sum(i)>max:
#       max=sum(i)
#       result=i
# print(f"Maximum sum of tuple:-{result} max value:-{max}")    



# Sort a tuple of tuples according to the second element of each tuple
#with lamba function
# data = ((1, 30), (2, 10), (3, 20))
# result=sorted(data,key=lambda x:x[1])
# print(tuple(result))



# #without lamba function
# from operator import itemgetter
# data = ((1, 30), (2, 10), (3, 20))
# result=tuple(sorted(data, key=itemgetter(1)))
# print(result)



# Create a tuple of student records and display the student who has the highest marks
# from operator import itemgetter
# students = (
#     ("Amit", 85),
#     ("Rahul", 92),
#     ("Ravi", 78)
# )
# result=max(students,key=itemgetter(1))
# print(result)




# Unpack a tuple into separate variables and calculate their sum
# data=(1,2,3,4,5)
# a,b,c,d,e,=(1,2,3,4,5)
# print(a,b,c,d,e)
# print(sum(data))


# Swap two variables using tuple unpacking without using a third variable
# data=(1,2,3,4,5)
# a,b,c,d,e,=(1,2,3,4,5)
# a,b=b,a
# print(a,b,c,d,e)



# Find the elements that appear exactly once in a tuple
# data=(1,2,6,7,54,3,2,1)
# dic={}
# for i in data:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1
# print(dic)  

# for key,value in dic.items():
#     if value==1:
#         print(key)




# Merge two tuples, remove duplicates, and sort the result
# data=(1,2,6,7,54,3,2,1)
# data_1=(2,4,5,6,8,4)
# merge_data=(data+data_1)
# print(merge_data)
# lis=list(merge_data)
# new_list=[]
# for i in lis:
#     if i not in new_list:
#         new_list.append(i)

# print(tuple(new_list))
# print(tuple(sorted(new_list)))




# Create a menu-driven program to perform tuple operations
# Display tuple--1
# Find maximum and minimum--2
# Count an element--3
# Search an element--4
# Calculate sum--5
# Convert tuple into list--6


# data=(2,7,5,3,8,4,27)
# display=print("""Display tuple--1
# Find maximum and minimum--2
# Count an element--3
# Search an element--4
# Calculate sum--5
# Convert tuple into list--6""")

# choose=input("Enter your choise:-")
# if choose=='1':
#     print(data)
# elif choose=='2':
#     print(max(data))
#     print(min(data))
# elif choose=='3':
#     print(data.count())
# elif choose=='4':
#     search_num=int(input("Enter search value:-"))
#     if search_num in data:
#         print(f"{search_num} number in tuple")
#     else:
#         print("NOT in tuple")
# elif choose=='5':
#     print(sum(data))
# elif choose=='6':
#     print(f"tuple into list converter :-{list(data)}")
# else:
#     print("Enterd Number is not valid")





# Find the union of two sets using union()
# set_1={1,2,3,4}
# set_2={1,5,6,7,8}
# print(set_1.union(set_2))



# Find the intersection of two sets using intersection()
# set_1={1,2,3,4}
# set_2={1,5,6,7,8}
# print(set_1.intersection(set_2))



# Find the difference between two sets using difference()
# set_1={1,2,3,4}
# set_2={1,5,6,7,8}
# print(set_1.difference(set_2))
# print(set_2.difference(set_1))



# Find the symmetric difference between two sets
# set_1={1,2,3,4}
# set_2={1,5,6,7,8}
# print(set_1.symmetric_difference(set_2))



# Check whether one set is a subset of another set.
# set_1={1,23,4,5,5,6,7,8,}
# set_2={5,6,7}
# print(set_2.issubset(set_1))       #true
# print(set_1.issubset(set_2))       #false



# Check whether one set is a superset of another set.
# sets={1,2,3,4,5,6,7,8}
# set_1={6,7,8}
# print(sets.issubset(set_1))      #false
# print(set_1.issubset(sets))      #true



# Check whether two sets are disjoint.
# set_1={1,2,3,4,5}
# set_2={6,7,8,8}
# set_3={9,8,7,6,5}

# print(set_1.isdisjoint(set_2))        # true       
# print(set_1.isdisjoint(set_3))        #false
# print(set_2.isdisjoint(set_3))        #false




# Find the common elements between three sets.
# set_1={1,2,3,4,5}
# set_2={6,7,8,8}
# set_3={9,8,7,6,5}

# # common=set_1.intersection(set_2,set_3)     # empty set becouse no element is comman in three set variable
# # print(common)


# # Another way mehtod
# comman=set_1 & set_2 & set_3
# print(comman)



# Convert a list containing duplicate elements into a set to remove duplicates
# lis=[1,2,3,4,5,5,4,3,3,6,6,7,7,44,]
# print(set(lis))                           # remove all dublicate values



# Convert a set into a sorted list.
# set_1={11,4,2,6,7,4,3}
# print(list(set_1))            # Give sorted list 




# Remove duplicate elements from a list without using dict.
# lis=[1,3,4,4,7,8,9,2,1,5]
# sets=set(lis)
# print(sets)


# Using loop 
# lis=[1,3,4,4,7,8,9,2,1,5]
# new_lis=[]
# for i in lis:
#     if i not in new_lis:
#         new_lis.append(i)

# print(new_lis)        




# Find all unique characters in a given string using a set
# string="suryakantram"
# new_string=set(string)
# print(new_string)



# Count the number of unique elements in a list.
# lis=[1,2,3,7,3,21,4,2,2,1,4,4]
# new_lis=set(lis)
# print(new_lis)
# print("Unique elements in list is :-",len(new_lis))



# Find common elements between two lists using sets.
# lis_1=[1,3,4,5,7,4,]
# lis_2=[6,4,2,9]
# print(set(lis_1).intersection(set(lis_2)))




# Find elements present in the first list but not in the second list.
# lis_1=[1,2,3,4,5,6]
# lis_2=[3,4,5,6]
# print(set(lis_1).difference(set(lis_2)))



# Find elements that appear in either of two lists but not in both.
# lis_1=[1,2,3,4,5,6]
# lis_2=[3,4,5,6,7,8,9]
# print(set(lis_1).symmetric_difference(lis_2))



# Check whether two strings contain exactly the same unique characters.
# string_1="suryakant"
# string_2="kantsurya"
# set_1=set(string_1)
# set_2=set(string_2)

# if set_1==set_2:
#     print("Both sting have contain same and unique characters")
# else:
#     print("Both are different")



# # Find duplicate elements in a list using sets
# lis=[1,3,3,2,4,6,3,2,1,6.7]
# seen=set()
# dublicate=set()
# for i in lis:
#     if i in seen:
#         dublicate.add(i)
#     else:
#         seen.add(i)
# print("Doublicate values in list:-",dublicate)
# print("list is :-",seen)                            




# Find missing numbers from 1 to N in a list
# lis=[1,2,3,4,5,6,7,8,10,12,13,14]
# missing=set()
# for i in range(min(lis),max(lis)+1):
#     if i not in lis:
#         missing.add(i)
# print("original list:-",lis)        
# print("missing number in list:-",missing)




# # Find the common subjects selected by three students using sets.
# lis=[]
# seen=set()
# dublicate=set()
# for i in range(3):
#     sub=input("Enter subject name:-")
#     lis.append(sub)

# for i in lis:
#     if i in seen:
#         dublicate.add(i)
#     else:
#         seen.add(i)

# print("origina list",lis)
# if dublicate == set():
#     print("NO subject comman:")
# else:
#     print("Comman subject is:-",dublicate)




# Second method
# student_1={"java","c++","python"}
# student_2={"c","java","c#"}
# student_3={"java","c#","python"}

# comman=student_1 &student_2 &student_3
# print("comman subject:-",comman)











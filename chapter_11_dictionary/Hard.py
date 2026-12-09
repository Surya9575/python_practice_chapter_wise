# Count the frequency of each word in a sentence.
# string="you are so lucky to having knowledge of python programming"
# frequency={}
# for i in string:
#     if i in frequency:
#         frequency[i]+=1
#     else:
#         frequency[i]=1
# print(frequency)        



# # Find the key having the maximum value in a dictionary.
# max_value=0
# max_key=None
# for key,vlaue in frequency.items():
#     if max_value<vlaue:
#         max_value=vlaue
#         max_key=key
# print(max_key,":",max_value)        
          


# # Find the key having the minimum value in a dictionary.
# min_value=float('inf')                     # float('inf')-----infinite value
# min_key=None
# for key,value in frequency.items():
#     if min_value>value:
#         min_value=value
#         min_key=key
# print(min_key,min_value)        



# # Calculate the sum of all values in a dictionary.
# sum_value=0
# for key,value in frequency.items():
#     sum_value+=value
# print(sum_value)    



# Find duplicate values in a dictionary.
# visited=set()
# dublicate=set()
# for key,value in frequency.items():
#     if value not in visited:
#         visited.add(value)
#     else:
#         dublicate.add(value)
# print(dublicate)        




# Sort a dictionary by its keys.
# print(sorted(frequency.keys()))



# Remove all dictionary elements whose values are less than 50.
# number={
#     "a":20,
#     "b":60,
#     "c":23,
#     "d":67
# }
# for key,value in list(number.items()):
#     if value<50:
#        x=number.pop(key)
#        print("Remove value:-",x)

# print(number)




# # Reverse a dictionary by swapping keys and values.
# num={}
# for i in range(1,6):
#     num[i]=i**2
# print(num)    
# reverse_dic={}
# for key,value in num.items():
#     reverse_dic[value]=key
# print(reverse_dic)
    



# Combine two dictionaries and add values for common keys.
# dic_1={
#     1:1,
#     2:4,
#     3:9,
#     4:16,
# }
# dic_2={
#     2:4,
#     3:9,
#     5:25,
#     6:36,
#     7:49,
# }
# combine=dic_1.copy()
# for key,value in dic_2.items():
#     if key in combine:
#         combine[key]+=value
#     else:
#         combine[key]=value
# print(combine)        















# # Print all keys and values using the items() method.
# student={
#     "Roll_no": 12345,
#     "name": "surya",
#     "age": 23,
#     "city": "bhopal",
#     "course": "MCA",
# }
# # for key ,value in student.items():
#     print(key,"=",value)



# Print all keys using the keys() method.
# for key ,vlaue in student.items():
#     print(key)

# Using key method
# print(student.keys())



# Print all values using the values() method.
# print(student.values())



# # Check whether a particular key exists in a dictionary.
# if "city" in student.keys() :
#     print("Exists key :")
# else:
#     print("NOT exists")
        


# Find the total number of key-value pairs using len().
# print(len(student))



# Create a dictionary from two lists: one containing keys and another containing values.
# lis_1=["name","age","course","city"]
# lis_2=["surya",23,"MCA","Bhopal"]

# student=dict(zip(lis_1,lis_2))             # build in fuction zip for convert into key/value pairs
# print(student)



# Merge two dictionaries into one.
#  Comparison
# | Method | Modifies original? | Creates new dictionary? |
# |---|---|---|
# | update() | Yes | No |
# | {**a, **b} | No | Yes |
# | a | b | No | Yes |

# student={
#     "name":"surya",
#     "age":23,
#     "course":"MCA"
# }
# Address={
#     "country":"india",
#     "state":"madhya pradesh",
#     "city":"bhopal",
# }
# student.update(Address)                          # modifies the original dictionary
# print(student)

# result={**student,**Address}                       # Create a new dictionary
# print(result)

# result= student | Address                         # Create a new dictionary
# print(result)




# Create a dictionary where numbers from 1 to 5 are keys and their squares are values. 
# number={
#     "1": 1,
#     "2": 4,
#     "3": 9,
#     "4": 16,
#     "5": 25
# }  
# print(number)

#Second method

# number={}
# for i in range(1,6):
#     number[i]=i**2
# print(number)    



# Use dictionary comprehension to create a dictionary of numbers and their cubes from 1 to 10.
# number={}
# for i in range(1,11):
#     number[i]=i**3
# print(number) 

# # Comprehension method
# number={i: i**3 for i in range(1,11)}
# print(number)



# Count the frequency of each character in a string using a dictionary.
string="you are learing python programming language"
frequency={}
for i in string:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
        
print(frequency)        














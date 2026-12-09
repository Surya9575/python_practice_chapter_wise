# # Write a program to take a string as input and print it
# name=input("Enter your name: ")
# print(name)

# Find the length of a string without using len()
# using len function 
# print(len(name))
# # without using len function
# len=0
# for i in name:
#     len+=1
# print(len)


# Print the first and last characters of a string
# print(name[0] , name[-1])


# Convert a string into uppercase and lowercase
# print(name.upper())
# print(name.lower())


# Reverse a string using slicing[start,stop,step]
# print(name[::-1])


# Count the number of vowels in a string
# vowel=0
# consonent=0
# for i in name:
#     if i in 'aeiou':
#         vowel+=1
#     else:
#         consonent+=1

# print(vowel,consonent)



# Count the number of spaces in a string
# space=0
# for i in name:
#     if i in ' ':
#         space+=1

# print(space)        


# Join two strings together
# surname=input("Enter your surname")
# print(name+' '+surname)


# Check whether a given word exists in a string
# paragraph="if you love me you can give me a way of success in my life but you are keep poling me in backword so what can i do for you"
# print(paragraph.find("love"))
# print(paragraph.index("love"))
# for i in paragraph:
#     if i in "love":
#         print("string is present in paragraph")
#     else:
#         print("sting is not present in paragraph")
# Write a program to count the frequency of each word in a text file.

# file=open("text.txt","x")         #<step-1> Create a txt file 
# file.close()

# file=open("text.txt","w")         #<step-2> Write some words
# file.write("File handling is a crucial aspect of Python programming that allows you to work with files on your computer’s file system. Whether you need to read data from files, write results to files, or manipulate file content, Python provides simple and powerful tools for these operations.")
# file.close()

# file=open("text.txt","r")         #<step-3> Open file read content and brack each word by seperated comma using split and store in list
# data=file.read()
# lis=data.split()
# dic={}
# for i in lis:
#     if i not in dic:
#         dic[i]=1
#     else:
#         dic[i]+=1

# print(dic)        





# # Write a program to find the longest word in a file.
# file=open("text.txt","r")
# data=file.read()
# lis=data.split()
# max=0
# max_str=None
# for i in lis:
#     if max<len(i):
#         max=len(i)
#         max_str=i
# print(f"Longest word in file is:-{max_str} and value:-{max}")        






# # Write a program to find the shortest word in a file.
# file=open("text.txt","r")
# data=file.read()
# lis=data.split()
# min=float('inf')
# min_str=None
# for i in lis:
#     if min>len(i):
#         min=len(i)
#         min_str=i
# print(f"Shortest word in file is:-{min_str} and value:-{min}")   





# Write a program to count uppercase and lowercase characters in a file.
# file=open("text.txt","r")
# data=file.read()
# Upper=0
# Lower=0
# for i in data:
#     if i.isupper():
#         Upper+=1
#     else:
#         Lower+=1
# print(f"Upper character in file paragragh is :-{Upper} and Lower characger is :-{Lower}")
# file.close()        





# Write a program to count vowels and consonants in a file.
# file=open("text.txt","r")
# data=file.read()
# vowel=0
# consonant=0
# for i in data:
#     if i in 'aeiouAEIOU':
#         vowel+=1
#     elif i.isalpha():
#         consonant+=1
# print(f"Vowels in file:-{vowel} and consonants:-{consonant}")
# file.close()        





# Write a program to search for a specific word in a file.
# file=open("text.txt","r")
# data=file.read()
# word=data.split()
# search=input("Enter Word which one you find in paragraph:-")
# if search in word:
#     print(f"Word is available in paragraph:-{search}")
# else:
#     print("NOT FOUND!")




# # Write a program to replace a specific word with another word in a file.
# file=open("text.txt","r")
# data=file.read()
# word=data.split()
# find=input("Enter word which one word you want to repleace:-")
# rep=input("Enter replacing word:-")
# if find in word:
#     data=data.replace(find,rep)
#     file.close()    
#     with open("text.txt","w") as file:
#         file.write(data)
#     print("Successfully repleace word!")
# else:
#     print("WORD NOT FOUND!")
# file.close()

# with open("text.txt","r") as file:
#     print(file.read())




# Write a program to display only those lines that contain a particular word.
# file=open("text.txt","r")
# data=file.readlines()
# particular_word=input("Enter a word whose line you want:-")
# for i in data:
#     if particular_word in i:
#         print(i)
#         break
# else:
#     print("Word NOT FOUND!")

# file.close()         






# Write a program to remove blank lines from a text file.
# file=open("text.txt","r")
# data=file.readlines()
# file.close()

# new_lines=[]
# for i in data:
#     if i.strip():
#         new_lines.append(i)      

# file=open("text.txt","w")
# file.writelines(new_lines)
# file.close()

# print("Blank space remove successfully!")




# # Write a program to reverse the contents of a text file and save them into another file.
# file=open("text.txt","r")
# data=file.read()
# word=data[::-1]
# file.close()
# with open("reverse.txt","w") as file:
#     file.write(word)

















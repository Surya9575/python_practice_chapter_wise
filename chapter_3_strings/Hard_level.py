# Check whether two strings are anagrams(for example= like=keli)
# s1=input("Enter a word: ")
# s2=input("Enter a word: ")
# for i in s1 and s2:
#     print("anagrams word")
# else:
#     print("NOT anagrams")

# by using shorted function
# s1=input("Enter a word")
# s2=input("Enter a word")
# if sorted(s1)==sorted(s2):
#     print("Anagrams word")
# else:
#     print("NOT anagrams")



# Find the first non-repeating character in a string
# word=input("Enter your wordd: ")
# for i in word:
#     if word.count(i)==1:
#         print("NON-repeating character is : ",i)
#         break
#     else:
#         print("There is no NON_repeating character")


#Second method using by dictionary[non-repeated first occurence]
# word=input("Enter a word")
# dic={}
# for i in word:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1

# print(dic) 
# for i in dic:
#     if dic[i]==1:
#         print("First non-repeated value is : ",i)
#         break




#Find the first repeating character in a string
# word=input("Enter your wordf: ")
# seen=set()
# for i in word:
#     if i in seen:
#         print("first repeated character in string is : ",i)
#         break
#     seen.add(i)
# else:
#     print("NON-repeated character")


# Reverse each word without changing word order
# word=input("Enter a word of line : ")
# s=word.split()

# result=[i[::-1] for i in s]
# print(" ".join(result))


# Capitalize every word without title()
# words=input("Enter your word")
# word=words.split()
# result=[i[0].upper()+i[1:].lower()
#         for i in word]

# print(" ".join(result))


# Find the most frequent character
# word=input("Enter a word")
# dic={}
# for i in word:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1

# print(dic)   
# most_frequent=""
# most_count=0
# for char,count in dic.items():   # char=Key count=value  dic.items=key and value pairs
#     if count>most_count:
#         most_count=count
#         most_frequent=char

# print(most_frequent,most_count)        



# Remove duplicate words
# word=input("Enter a word")
# lis=[]
# for i in word.split():
#     if i not in lis:
#         lis.append(i)

# print(" ".join(lis))    



# Check whether a string contains only digits without isdigit()
# num=input("enter a number not char")
# for i in num:
#     if i < "0" or i > "9":
#         print("Not all digits")
#         break
# else:
#     print("only digits")



# Count letters, digits, spaces, and special characters
# word=input("Enter your word anything : ")
# letter=0
# digits=0
# spaces=0
# special=0
# for i in word:
#     if i.isalpha():
#         letter+=1
#     elif i.isdigit():
#         digits+=1
#     elif i in " ":
#         spaces+=1
#     else:
#         special+=1

# print("Letters:",letter ,"Digits",digits ,"Spaces",spaces , "Special",special)        



# Find duplicate characters and their frequencies
# word=input("Enter a word: ")
# dic={}
# for i in word:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1

# print(dic)
# most_frequency=""
# most_count=0
# for char,count in dic.items():
#     if count>most_count:
#         most_count=count
#         most_frequency=char
        

# print("most_frequency",most_frequency,"most_count",most_count)
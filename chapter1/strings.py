# name=str(input("Enter your name as a user : \n"))
# print(name)
# print(len(name))
# print(name[0])
# print(name[-1])
# for i in name:
#     print(i)

# for i in name:
#     print(i)
      
# print(name.upper())
# print(name.lower())
# print(name[::-1])

# name="surya" 
# nick="kanta"
# # if name==0:
# #     print("string is empty ", name)

# # else:
# #     print("string have someting value", name)  
    
# print(name+nick)    

# name="suryakant"
# for i in range(len(name)):
#     print(i,' ' ,name[i])

# name=input("enter a string : \n")
# check_char=input("enter a one character which one you want to check it is available ro not \n")
# for i in name:
#     if(i==check_char):
#         print("the character is available in name :")
#     else:
#         print("Not available")

# print(str.find("youyr"))
# print(str.index("youruj"))
# str= "Hello bro i am here behind you"
# count=0
# for i in str:
#     if i in "aeiouAEIOU":
#         count +=1

# print("Vowels in =" ,count)   
 
#count the string without using len() function
# str="Hello"
# count=0
# for i in str:
#     if i in str :
#         count += 1

# print(count)

#count a string of upper and lower characters
# str=input("Enter your string")
# uppor=0
# lower=0
# for ch in str:
#     if ch in str.upper():
#         uppor += 1
#     else:
#         lower +=1

# print("Upper string count is :",uppor)            
# print("Lower string count is :",lower)            

# s=input("ente your string value")
# upper=0
# lower=0
# for i in s:
#     if i.isupper():
#         upper +=1
#     else:
#         lower +=1

# print("Upper count is :", upper)        
# print("Lower count is :", lower)        

#program of palindrome string
# s=input("enter your string value")
# if s==s[::-1]:
#     print("string is palindrome")
# else:
#     print("Not is palindrome from")


# #split() function does sentence into word
# s=input("enter your string")
# word=s.split()
# print("Number of word =", word)


str=input("enter your string value")
word= str.split()
longest= max(word,key=len)
print("Longest value of string is :", longest)

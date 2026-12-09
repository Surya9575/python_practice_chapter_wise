# Check whether a string is a palindrome
# word=input("Enter any word")
# if word==word[::-1]:
#     print("Word is palindrome")
# else:
#     print("NOT a palindrome")


# Count how many times a particular character occurs in a string
# word=input("Enter any word")
# print(word.count("s"))


# Count the number of words in a sentence
# paragraph="you are so lucky becouse you have allmost everything like phone laptop and usfull tools for your education"
# word_spaces=0
# word=0
# for i in paragraph:
#     if i in " ":
#         word_spaces+=1
#     else:
#         word+=1

# print(word_spaces)
# print(word)        


# Remove all spaces from a string
# print(paragraph.strip())   #it is remove extra spaces in starting and ending of string 
# print(paragraph.replace(" ",""))  #for this you can remove all spacese in paragraph


# Replace all spaces with hyphens (-)
# print(paragraph.replace(" ","_"))


# Count uppercase and lowercase letters separately
# upper=0
# lower=0
# for i in paragraph:
#     if paragraph.isupper():
#         upper+=1
#     else:
#         lower+=1

# print(upper)        
# print(lower)     


# Find the longest word in a sentence
# split_word=paragraph.split()
# largest=" "
# for i in split_word:
#     if len(i)>len(largest):
#         largest=i

# print(largest)


# Find the shortest word in a sentence
# split=paragraph.split()
# lowest=" "
# for i in split:
#     if len(i)<=len(lowest):      #WRONG ANSWER
#         lowest=i
# print(lowest) 



# Remove duplicate characters while preserving their order
# word="you are angry when you "
# p=""
# for i in word:
#     if i not in p:
#         p=p+i 

# print(p)        


# Count the frequency of each character in a string
# word="i am very sad becouse of you"
# char=input("which char frequency you want to check")
# count=0
# for i in word:
#     if i ==char:
#         count+=1

# print(count)



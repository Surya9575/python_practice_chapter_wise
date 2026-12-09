# Given two lists of student roll numbers, find students who enrolled in both courses.
# course_1=[101,102,103,104,105]
# course_2=[105,106,103,107,108]

# comman= set(course_1) & set(course_2)
# print("Comman student roll numbers who enrolled both course :-",comman)



# Find students who enrolled in only one of two courses.
# course_1=[101,102,103,104,105]
# course_2=[105,106,103,107,108]

# set_1=set(course_1)
# set_2=set(course_2)

# print("Who enrolled only one subject :-",set_1.symmetric_difference(set_2))




# # Find the unique words in a sentence using a set.
# sentance="you are so lucky becouse you have me and no one can touch you becouse i am bad boy "
# word=sentance.split()
# unique=set(word)
# print(unique)



# # Find the words common to two sentences.
# sentance_1="surya is a queick learner and he like to learn new technology and use there knowledge in real life problems"
# sentance_2="coming to my technical knowledge so i have knowledge of python programing and DBMS and sql"

# word_1=sentance_1.split()
# word_2=sentance_2.split()

# comman=set(word_1) & set(word_2)
# print("Comman word in two sentances is :-",comman)




# Find all pairs of elements from a list whose sum equals a target value.
# lis=[1,8,5,3,7,2,4,8,9,4,2,4]
# target=9
# pairs=[]
# for i in range(len(lis)):
#     for j in range(1,len(lis)):
#         if lis[i]+lis[j]==target:
#             pairs.append((lis[i],lis[j]))
# print("target=9 and pairs of target is :-",set(pairs))            




# Check whether two lists contain the same elements, ignoring order and duplicates.
# lis_1=[3,2,1,4,5]
# lis_2=[5,4,3,2,1]

# set_1=set(lis_1)
# set_2=set(lis_2)

# if set_1==set_2:
#     print("Both container elements have same value")
# else:
#     print("Both have different elements")




# Find the longest consecutive sequence in an unsorted list using a set.
# lis=[1,4,6,7,4,5,6,7,9,0,7,6,5,44,33,22,11]
# set_1=set(lis)
# print(set_1)
# longest=0
# for i in set_1:
#     if i-1 not in set_1:
#         current_num=i
#         count=1

#         while current_num+1 in set_1:
#             current_num+=1
#             count+=1

#         longest=max(longest,count)
# print(longest)            
     



# # Find all elements that occur exactly once in a list.
# lis=[3,2,4,5,4,3,2,1,4,3,7,8,9]
# dic={}
# for i in lis:
#     if i not in dic:
#         dic[i]=1
#     else:
#         dic[i]+=1

# for key, value in dic.items():
#     if value==1:
#         print(key,end=" ")    




# Given multiple sets representing users' interests, find the interests common to every user.
# set_1={"criket","hokey","basketball"}
# set_2={"bollyball","hokey","kabadi"}
# set_3={"hokey","criket","chess"}
# set_4={"criket","hokey","kisti"}

# comman= set_1 & set_2 & set_3 & set_4
# print("Comman favorate game for all user is:-",comman)



# Build a simple course registration system using sets:
# available_courses = {"Python", "Java", "SQL", "C++", "Web Development"}

# registered_courses = set()

# while True:

#     print("\n===== COURSE REGISTRATION SYSTEM =====")
#     print("1. View available courses")
#     print("2. Register for a course")
#     print("3. View registered courses")
#     print("4. Cancel registration")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         print("Available courses:", available_courses)

#     elif choice == "2":
#         course = input("Enter course name: ")

#         if course in registered_courses:
#             print("You are already registered!")

#         elif course in available_courses:
#             registered_courses.add(course)
#             print("Registration successful!")

#         else:
#             print("Course not available!")

#     elif choice == "3":
#         print("Your registered courses:", registered_courses)

#     elif choice == "4":
#         course = input("Enter course to cancel: ")

#         if course in registered_courses:
#             registered_courses.remove(course)
#             print("Registration cancelled!")
#         else:
#             print("You are not registered for this course.")

#     elif choice == "5":
#         print("Thank you for using our system!")
#         break

#     else:
#         print("Invalid choice! Try again.")






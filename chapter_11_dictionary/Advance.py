# Create a nested dictionary containing details of three students, including name, age and marks.
# student={
#     1: {
#         "name":"surya",
#         "age":23,
#         "Total marks":98
#     },

#     2: {
#         "name":"sachin",
#         "age":22,
#         "Total marks": 78
#     },
#     3: {
#         "name":"nishant",
#         "age": 23,
#         "Total marks": 67
#     }
# }
# print(student)



# Access a particular student's marks from a nested dictionary.
# print(student[1])
# print(student[2])
# print(student[3])
# print(student[3]["Total marks"])
# print(student[2]["Total marks"])
# print(student[1]["Total marks"])




# Update a particular student's marks in a nested dictionary.
# student[2]["Total marks"]=66
# print(student[2])



# Add a new student to an existing nested dictionary.
# student[4]={
#     "name":"aakash",
#     "age":23,
#     "Total marks":35
# }
# print(student)




# Find the student who scored the highest marks.
# highest=0
# toper=None
# for roll,marks in student.items():
#     if marks["Total marks"]>highest:
#         highest=marks["Total marks"]
#         toper=marks["name"]

# print(toper,highest)


# # Second Method
# toper_id=max(student, key=lambda x: student[x]["Total marks"])
# print(student[toper_id]["name"])
# print(student[toper_id]["Total marks"])




# Calculate the average marks of all students.
# average=0
# for key,value in student.items():
#     average+=value["Total marks"]
# print(average/4)



# # Calculate the average marks of all students.
# student={
#     "surya":{
#         "maths":98,
#         "physics":87,
#         "chemistry":89
#     },
#     "kanta":{
#        "maths":96,
#         "physics":74,
#         "chemistry":73

#     },
#     "abhi":{
#             "maths":98,
#             "physics":87,
#             "chemistry":89
#             }
# }

# for key ,value in student.items():
#     total=sum(value.values())
#     count=len(value)
#     avr=total/count
#     print(f"{key} : {avr}")
    



# Convert a list of tuples into a dictionary.
# tup=[
#     ("name","surya"),
#     ("name1","abhi"),
#     ("name2","kanta"),
#     ("name3","aru")
# ]

# dic=dict(tup)
# print(dic)




# Convert a dictionary into a list of tuples
# def new_func():
#     student={
#     "name":"surya",
#     "age":23,
#     "course":"MCA"
# }
#     lis=list(student.items())
#     print(lis)

# new_func()




# Group words according to their first character using a dictionary.
# words=["apple","aru","abhi","banana","barry","binney","kurra","kriti","surya","subhi","parvin","pyara"]
# dis={}
# for i in words:
#     if i[0] not in dis:
#         dis[i[0]]=[i]
#     else:
#         dis[i[0]].append(i)

# print(dis)




# Create a dictionary that stores each number and its frequency in a list.
# lis=[2,35,2,7,9,3,9,0,5,4,3,2,6,7,85,3,254,43,23,3,6]
# dis={}
# for i in lis:
#     if i in dis:
#         dis[i]+=1
#     else:
#         dis[i]=1

# print(dis)










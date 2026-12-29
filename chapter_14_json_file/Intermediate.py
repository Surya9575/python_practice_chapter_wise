# Write a program to add a new key-value pair to an existing JSON object.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# data[0]["email"]="surya@gamil.com"

# with open("student.json","w") as file:
#     json.dump(data,file,indent=4)

# print("New key-vlaue pairs added successfully in student!")    





# Write a program to update a student's age in a JSON file.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# data[1]["age"]=23

# with open("student.json","w") as file:
#     json.dump(data,file,indent=4)

# print("successfully add age in index 2 !")






# # Write a program to delete a particular key from JSON data.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# del data[0]["email"]

# with open("student.json","w") as file:
#     json.dump(data,file,indent=4)

# print("successfully Remove particular key value pairs!")





# # Write a program to add a new student record to an existing JSON file.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# student={
#     "Roll":input("Enter your roll number:-"),
#     "name":input("Enter your name:-"),
#     "course":input("Enter your course:-"),                  # Wrong answer 
#     "city":input("Enter Your city:-")
# }

# data.append(student)

# with open("student.json","w") as file:
#     json.dump(data,file,indent=3)
# print("Successfully add student details!")    



# import json
# with open("student.json","r") as file:
#     data=file.read()

#     if data.strip():
#         new_data=json.loads(data)
#     else:
#         new_data=[]

# student={
#     "roll":input("Enter student roll number:-"),
#     "name":input("Enter student name:-"),
#     "course":input("Enter student Enrolled course:-")
# }

# new_data.append(student)

# with open("student.json","w") as file:
#     json.dump(new_data,file,indent=4)

# print("Student successfully added!")
    




# # Write a program to search for a student using their roll number.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# search=input("Enter roll number:-")
# for i in data:
#     if i["roll"]==search:
#         print(i)
#         break
# else:
#     print("Roll number not found")
    




# # Write a program to count the total number of student records in a JSON file.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# new_data=len(data)
# print(new_data)





# Write a program to display only student names from a JSON file.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# for i in data:
#     for key,value in i.items():
#         if key=="name":
#             print(key,value)


# Second method
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# for i in data:
#     print(i["name"])





# Adding marks in json file 
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# for i in range(len(data)):
#     marks=[]
#     for j in range(3):
#         mark=int(input("Enter your marks of 3 subject:-"))
#         marks.append(mark)

#     data[i]["marks"]=marks

# with open("student.json","w") as file:
#     json.dump(data,file,indent=4)

# print("Successfully add marks in json file")





# # Write a program to calculate the average marks of students stored in JSON.
# import json
# import math
# with open("student.json","r") as file:
#     data=json.load(file)

# for i in data:
#     total=sum(i["marks"])
#     avg=total/(len(i["marks"]))
#     i["average"]=avg
#     print(f"{i["name"]} average marks is :-{avg}")

# with open("student.json","w") as file:
#     json.dump(data,file,indent=4)





# # Write a program to find the student with the highest marks.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)

# max_num=0
# max_name=None
# for i in data:
#     if max_num<i["average"]:
#         max_num=i["average"]
#         max_name=i["name"]

# print(f"First in class is {max_name} with {max_num} Marks!")





# Write a program to sort student records by marks.
# import json

# with open("student.json", "r") as file:
#     data = json.load(file)

# for i in range(len(data)):
#     for j in range(len(data)-1-i):

#         if data[j]["average"] < data[j+1]["average"]:
#             data[j], data[j+1] = data[j+1], data[j]

# for student in data:
#     print(student["name"], student["average"])










































































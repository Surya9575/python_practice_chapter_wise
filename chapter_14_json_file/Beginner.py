# Write a Python program to import the json module.
# import json

# Create a Python dictionary containing student details and convert it into a JSON string using json.dumps().
# import json 
# student={
#     "roll no.":1234,
#     "name":"surya",
#     "course":"MCA",
#     "city":"Bhopal"
# }
# json_string=json.dumps(student)
# print(json_string)
# print("Successfully convert dictionry to json string!")



# # Write a program to convert a JSON string into a Python dictionary using json.loads().
# python_string=json.loads(json_string)
# print(python_string)
# print("Successfully convert json string to python dictionary string")




# Create a JSON file named student.json and store student details in it.
# import json
# student={
#     "name":"surya",
#     "roll no.":1234,
#     "course":"MCA",
#     "city":"Bhopal"
# }
# with open("student.json","w") as file:
#     json.dump(student,file,indent=4)
# print("Successfully write python dictionary into json file!")




# Write a program to read and display data from student.json.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)
# print(data)    





# # Write a program to convert a Python dictionary into JSON format using json.dump().
# import json
# employee={
#     "EMP_Id":101,
#     "name":"surya",
#     "dept":"software engineer",
#     "city":"bhopal"
# }
# with open("student.json","w") as file:
#     json.dump(employee,file,indent=4)

# with open("student.json","r") as file:
#     data=json.load(file)
# print(data)    





# # Write a program to read JSON data from a file using json.load().
# import json
# with open("student.json","r") as file:
#     data=json.load(file)
# print(data)    
    




# Write a program to store multiple student records in a JSON file.
# import json
# while True:
#     print("1.Add student detail")
#     print("2.exit")
#     choice=input("Enter your choice :-")
#     if choice=='1':
#         student={
#             "roll no.":input("Enter your roll no.:-"),
#             "name":input("Enter your name:-"),
#             "Course":input("Enter your course:-"),
#             "city":input("Enter your city:-")
#         }
#         with open("student.json","a") as file:
#             json.dump(student,file,indent=3)

#         print("Successfully add a student!")
#     elif choice=='2':
#         print("Thank You for visiting json file!")
#         break
#     else:
#         print("Invalid choice please choice between 1 to 2")


# import os
# import json
# while True:
#     print("1.Add student details")
#     print("2.exit")
#     choice=input("Enter your choice :-")
#     if choice=='1':
#         student={
#             "Roll":input("Enter Your roll number:-"),
#             "name":input("Enter your name:-"),
#             "course":input("Enter your course:-"),
#             "city":input("Enter your city:-")
#         }
        
#         if os.path.exists("student.json"):
#             try:
#                 with open("student.json","r") as file:
#                     lis=json.load(file)
#             except json.JSONDecodeError:
#                 lis=[]
#         else:
#             lis=[]

#         lis.append(student)

#         with open("student.json","w") as file:
#             json.dump(lis,file,indent=3)

#         print("student detail add successfully !")
#     elif choice=='2':
#         print("Thank You for visiting json file!")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 2")    







# Write a program to display all student records from a JSON file.
# import json
# with open("student.json","r") as file:         # Display all detail wihout any formatting
#     data=json.load(file)
# print(data)    



# import json
# with open("student.json","r") as file:
#     data=json.load(file)
# for i in data:
#     print(f"Roll number:-{i["Roll"]}")    
#     print(f"Roll number:-{i["name"]}")    
#     print(f"Roll number:-{i["course"]}")    
#     print(f"Roll number:-{i["city"]}")
#     print("_________________________________")    




# Write a program to print JSON data in a readable format using indent=4.
# import json
# with open("student.json","r") as file:
#     data=json.load(file)
# print(json.dumps(data,indent=4))
























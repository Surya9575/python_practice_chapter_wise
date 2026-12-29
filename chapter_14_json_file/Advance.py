# # Create a nested JSON object containing student details, address, and marks.
# import json
# with open("student1.json","r") as file:
#     data=file.read()

#     if data.strip():
#         new_data=json.loads(data)
#     else:
#         new_data=[]

# sub=["hindi","english","maths","science","sanshktrit"]
# mark1=[]
# for i in sub:
#     mark=input(f"Enter {i} marks:-")
#     mark1.append(mark)
# student={
#     "name":input("Enter your name:-"),
#     "roll":input("Enter Your roll number:-"),
#     "course":input("Enter your course:-"),
#     "age":int(input("Enter your age:-")),
#     "address":input("Enter your  address:-"),
#     "marks":mark1
# }

# new_data.append(student)

# with open("student1.json","w") as file:
#     json.dump(new_data,file,indent=4)




# # Advance version
# import os 
# import json

# filename="student1.json"
# if os.path.exists(filename) and os.path.getsize(filename)>0:
#     with open(filename,"r") as file:
#         student=json.load(file)
# else:
#     student=[]

# student_d={
#     "roll":input("Enter your roll number:-"),
#     "name":input("Enter your name:-"),
#     "course":input("Enter your course:-"),
#     "address":{
#         "city":input("Enter your city:-"),
#         "distict":input("Enter your distict:-"),
#         "state":input("Enter Your state:-")
#     },
#     "marks":{}
# }

# subject=["python","ML","AI","distributed system","data mining"]
# for i in subject:
#     mark=int(input(f"Enter {i} marks:-"))
#     student_d["marks"][i]=mark

# student.append(student_d)    

# with open("student1.json","w") as file:
#     json.dump(student,file,indent=4)





# # Write a program to access a value from nested JSON data.
# import json
# with open("student1.json","r") as file:
#     data=json.load(file)

# roll=input("Enter you roll number:-")
# for i in data:
#     if i["roll"]==roll:
#         print(i)
#         break
# else:
#     print("Recode Not Found!")





# Write a program to update a nested JSON value, such as a student's city.
# import json
# with open("student1.json","r") as file:
#     data=json.load(file)


# roll=input("Enter your roll number:-")
# for i in data:
#     if i["roll"]==roll:
#         print(i)
#         new_city=input("Enter your new city:-")
#         print("Old_City:-",i["address"]["city"])
#         i["address"]["city"]=new_city
#         print("successfully update city:")
#         print("Old_City:-",i["address"]["city"])

#         with open("student1.json","w") as file:
#             json.dump(data,file,indent=4)
#         print("Information Updated successfully!")    
#         break
# else:
#     print("Recode Not Found!")





# Write a program to convert a list of Python dictionaries into a JSON array.
# import json

# student=[{"roll":104,"name":"aakash","course":"ITI","address":{"city":"jabalpur","district":"jabalpur","state":"MP"},"mraks":{"math":34,"engglish":34}}]
# with open("student1.json","w") as file:
#     json.dump(student,file,indent=4)
# print("successfully convert a list of python dictionary into json file")    






# # Write a program to convert a JSON array into a Python list.
# import json
# with open("student1.json","r") as file:
#     data=json.load(file)

# print(data)
# print("successfully convert json file data into python dictionary list ")





# # Write a program to handle invalid JSON data using json.JSONDecodeError.
# import json
# try:
#     with open("student1.json","r") as file:
#         data=json.load(file)
    
    
#         print(data)
#         print("successfully read data form json file")
# except json.JSONDecodeError as j:
#     print(j)






# # Write a program to handle FileNotFoundError while reading a JSON file.
# import json
# try:
#     with open("student1.json","r") as file:
#         data=json.load(file)
    
    
#         print(data)
#         print("successfully read data form json file")
# except json.JSONDecodeError as j:
#     print(j)

# except FileNotFoundError:
#     print("File not found in desktop location!")
        




# # Write a program to check whether a JSON file contains valid JSON data.
# import json
# try:
#     with open("student1.json","r") as file:
#         data=json.load(file)

#     print("valid json file")
#     print(data)
# except json.JSONDecodeError:
#     print("Invalid json file")
# except FileNotFoundError as e:
#     print("File not found!")    






# Write a program to merge two JSON files into one JSON file.
# import json
# with open("student1.json","r") as file:
#     data1=json.load(file)

# with open("student.json","r") as file:
#     data2=json.load(file)

# # Merge two file into one json file
# data1.extend(data2)

# with open("merge.json","w") as file:
#     json.dump(data1,file,indent=4)

# print("successfully merge two json file into one json file")





# # Write a program to compare two JSON objects and check whether their data is equal.
# import json
# with open("student1.json","r") as file:
#     data1=json.load(file)
# with open("student.json","r") as file:
#     data2=json.load(file)

# if len(data1)==len(data2):
#     print("Both having equal data in json file")
# else:
#     print("Unequal data")



















































































     
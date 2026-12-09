# Build a simple student management system using dictionaries:
# - Add a student.
# - Update student details.
# - Delete a student.
# - Search for a student.
# - Display all students.



# Adding student
# student={}
# id=int(input("Enter student ID:-"))
# if id in student:
#     print("Student already exist!")
# else:
#     student[id]={
#         "name": input("Enter your name:-"),
#         "age": int(input("Enter your age:-")),
#         "course": input("Enter your course:-"),
#         "branch": input("Enter your branch:-")
#     }

# print(student)    


# Updating student
# En_no=int(input("Enter student Enrollment number:-"))
# if En_no not in student:
#     print("Student not found")
# else:
#     update=input("which data you want to change< name,age,course,branch >just input:-")
#     # student[id][f"{update}"]=input("Enter correct data:-")          # You can use 
#     student[En_no][update]=input("Enter correct data:-")              # This is right way
#     print("Update details successfully")

# print(student)    



# Deleting a student details
# En_roll=int(input("Enter you Enrollement Nomber:-"))
# if En_roll not in student:
#     print("Student Not Found!")
# else:
#     del student[En_roll]                       # You can use pop method also student.pop(key)
#     print("Successfully deleted student details!")
# print(student)    



# # Search student details by enrollement number
# En_roll=int(input("Enter Enrollement number:-"))
# if En_roll not in student:
#     print("Student not found")
# else:
#     # print(student[En_roll])                       # Use for all details
#     for key,value in student[En_roll].items():      # Clear and professinal way
#         print(key,":",value)



# Display all students
# for key,value in student.items():
#     print(key,":",value)





# All logical conditions combine together
# student={}
# while True:
#         print("===== STUDENT MANAGEMENT SYSTEM =====")
#         print("""1. Add Student
#         2. Update Student
#         3. Delete Student
#         4. Search Student
#         5. Display All Students
#         6. Exit""")
        
#         choise=input("Enter you choise using number:-")
#         if choise=='1':
#             id=int(input("Enter a student ID:-"))
#             if id not in student:
#                 student[id]={
#                     "name":input("Enter your name:-"),
#                     "age":int(input("Enter you age:-")),
#                     "course":input("Enter you course:-"),
#                     "branch":input("Enter you branch:-")
#                 }
#             else:
#                 print("Student ID is already Exist!")
#         elif choise=='2':
#                 En_no=int(input("Enter student Enrollment number:-"))
#                 if En_no not in student:
#                     print("Student not found")
#                 else:
#                     update=input("which data you want to change< name,age,course,branch >just input:-")
#                     # student[id][f"{update}"]=input("Enter correct data:-")          # You can use 
#                     student[En_no][update]=input("Enter correct data:-")              # This is right way
#                     print("Update details successfully")
        
#         elif choise=='3':
#                 En_roll=int(input("Enter you Enrollement Nomber:-"))
#                 if En_roll not in student:
#                     print("Student Not Found!")
#                 else:
#                     del student[En_roll]                       # You can use pop method also student.pop(key)
#                     print("Successfully deleted student details!")
#                 print(student)    
        
#         elif choise=='4':
#              # # Search student details by enrollement number
#                 En_roll=int(input("Enter Enrollement number:-"))
#                 if En_roll not in student:
#                     print("Student not found")
#                 else:
#                     # print(student[En_roll])                       # Use for all details
#                     for key,value in student[En_roll].items():      # Clear and professinal way
#                         print(key,":",value)
        
#         elif choise=='5':
#              # Display all students
#             for key,value in student.items():
#                 print(key,":",value)
        
#         elif choise=='6':
#              print("Thank you for using system:!")
#              break
#         else:
#              print("Invalid input")
     
# print(student)                     





# Build a simple phonebook using dictionaries:
# - Add contact name and phone number.
# - Search for a contact.
# - Update a contact number.
# - Delete a contact.
# - Display all contacts.


# #1.Add contact name and phone number. 
# phoonebook={}
# name=input("Enter you contact name:-")
# phone_no=input("Enter you contact number:-")

# if name not in phoonebook:
#     phoonebook[name]=phone_no
# else:
#     print("User contact name already exist!")
# print(phoonebook)
 


# #2.Search for a contact
# name=input("Enter user name:-")
# if name in phoonebook:
#     print("Usre found:-",phoonebook[name])
# else:
#     print("User Not exits!")



# #3.Update a contact number.
# name=input("Enter user name:-")
# if name in phoonebook:
#     new_num=input("Enter new number:-")
#     phoonebook[name]=new_num
#     print("Successfully Updated number!")
# else:
#     print("User does not exist")



# #4.Delete a contact
# name=input("Enter user name:-")
# if name in phoonebook:
#     del phoonebook[name]
#     print("Successfully deleted a contact!")
# else:
#     print("User Does Not Exist!")



# #5.Display all contacts.
# for key,value in phoonebook.items():
#     print(phoonebook[key])






# phoonebook={}
# while True:
#     print("1. Add Contact")
#     print("2. Search Contact")
#     print("3. Update Contact")
#     print("4. Delete Contact")
#     print("5. Display Contacts")
#     print("6. Exit")

#     choice = input("Enter your choice: ")

#     if choice=="1":
#         #1.Add contact name and phone number. 
#         name=input("Enter you contact name:-")
#         phone_no=input("Enter you contact number:-")
#         if name not in phoonebook:
#             phoonebook[name]=phone_no
#             print("Contact Added successfully!")
#         else:
#             print("User name already exist!")
#     elif choice=="2":
#         #2.Search for a contact
#         name=input("Enter user name:-")
#         if name in phoonebook:
#             print("Usre found:-",phoonebook[name])
#         else:
#             print("User Not exits!")

#     elif choice=="3":
#         #3.Update a contact number.
#         name=input("Enter user name:-")
#         if name in phoonebook:
#             new_num=input("Enter new number:-")
#             phoonebook[name]=new_num
#             print("Successfully Updated number!")
#         else:
#             print("User does not exist")

#     elif choice=="4":
#         #4.Delete a contact
#         name=input("Enter user name:-")
#         if name in phoonebook:
#             del phoonebook[name]
#             print("Successfully deleted a contact!")
#         else:
#             print("User Does Not Exist!")

#     elif choice=="5":
#         #5.Display all contacts.
#         for key,value in phoonebook.items():
#             print(key ,":",value)

#     elif choice=="6":
#         print("Thank you for coming: see you next time!")
#         break

#     else:
#         print("Invalid input:")




    


# Create a simple inventory management system containing product names and quantities. Allow users to add, update and remove products
# print("<=============Simple inventory management system==================> ")
# inventory={}
# while True:
#     print("1.Add product name and quantity")
#     print("2.Update product")
#     print("3.Remove product")
#     print("4.Display all product")
#     print("5.Exist in inventory")

#     choice=input("Enter you choice 1 to 5:-")
#     if choice=="1":
#         product_name=input("Enter product name:-")
#         product_quntity=input("Quantity:-")
#         if product_name not in inventory:
#             inventory[product_name]=product_quntity
#             print("Added product successfully!")
#         else:
#             print("product already exist!")
#     elif choice=="2":
#         product_name=input("Enter product name:-")
#         if product_name in inventory:
#             new_quantity=input("Enter new quantity:-")
#             inventory[product_name]=new_quantity
#             print("Updated Quantity successfully")
#         else:
#             print("Product name not exist!")

#     elif choice=="3":
#         product_name=input("Enter product name:-")
#         if product_name in inventory:
#             del inventory[product_name]
#             print("Remove Product successfully!")
#         else:
#             print("Product name not fount!")

#     elif choice=="4":
#         for key,value in inventory.items():
#             print(key,":",value)

#     elif choice=="5":
#         print("Thank you for coming see you next time:!")
#         break
#     else:
#         print("Invalid choice please Enter 1 to 5 :!")







# Create a dictionary representing employee details and calculate the total salary of all employees.
# employee={}
# while True:
#     print("1.Add employee detail")
#     print("2.Display employee details")
#     print("3.claculate total salary of all employees")
#     print("4.for exit")

#     choice=input("Enter 1 to 3 optiond:-")
#     if choice=="1":
#         emp_id=int(input("Enter Employee Id:-"))
#         if emp_id not in employee:
#             employee[emp_id]={
#                 "name":input("Enter name of employee:-"),
#                 "age":int(input("Enter employee age:-")),
#                 "depertment":input("Enter employee depertment:-"),
#                 "position":input("Enter employee position:-"),
#                 "salary":int(input("Enter employee salary:-"))
#             }
#             print("Added employee detail is successfull:!")
#         else:
#             print("Employee id is already exist!")
#     elif choice=="2":
#         print("All Emp Details:-",employee)
#     elif choice=="3":
#         total_salary=0
#         for emp_id,detail in employee.items():
#             total_salary+=detail["salary"]
#         print("Total employees salary is :-",total_salary)
#     elif choice=="4":
#         print("Thank you for visiting :")
#         break
#     else:
#         print("Invalid number please enter between 1 to 4:")






# Merge multiple dictionaries into one dictionary.
# dict1 = {"a": 10, "b": 20}
# dict2 = {"c": 30, "d": 40}
# dict3 = {"e": 50, "f": 60}
# dis={}
# for dictionary in (dict1,dict2,dict3):
#     dis.update(dictionary)
# print(dis)





# Create a simple shopping cart using a dictionary:
# - Add products and prices.
# - Update product quantities.
# - Remove products.
# - Calculate the total bill

# shopping_cart={}
# while True:
#     print("1.Add product name,prices,quantities:")
#     print("2.Update product quantity:")
#     print("3.Remove products:")
#     print("4.Display all product:")
#     print("5.Calculate the total bill:")
#     print("6.For exit")

#     choice=input("Enter your option between 1 to 5:-")
#     if choice=="1":
#         pro_name=input("Enter product name:-")
#         if pro_name not in shopping_cart:
#             shopping_cart[pro_name]={
#                 "price":int(input("Enter price of product:-")),
#                 "quantity":int(input("Enter the quantities:-"))
#             }
#         else:
#             print("product already exist!")
#     elif choice=="2":
#         pro_name=input("Enter product name:-")
#         if pro_name in shopping_cart:
#             shopping_cart[pro_name]["quantity"]=input("Enter you new quantity:-")
#             print("Successfully updated !")
#         else:
#             print("product name does not exist!")
#     elif choice=="3":
#         pro_name=input("Enter product name:-")
#         if pro_name in shopping_cart:
#             del pro_name
#             print("Remove the product successfully!")
#         else:
#             print("Product does not exist!")
#     elif choice=="4":
#         print("All printed bill:-",shopping_cart)
    
#     elif choice=="5":
#         total_bill=0
#         for key,value in shopping_cart.items():
#             total_bill+=value["price"]*value["quantity"]
#         print("Total bill :-",total_bill)
#     elif choice=="6":
#         print("Thank you for shoping:!")
#         break
#     else:
#         print("Invalid input please enter between 1 to 5 !")    
        









# . Create a word-frequency counter that:
# - Accepts a paragraph.
# - Counts each word.
# - Displays the most frequently used word.
# - Displays the least frequently used word.
# - Displays all words in alphabetical order.

paragraph="""Protein powders, vitamin tablets, herbal extracts, and products marketed for weight management or gut health are increasingly sold through pharmacies, gyms, and online platforms. But despite their medicinal-sounding claims and packaging, these products are regulated as food and cannot be marketed as medicines.The rules governing these products were laid down nationally by the Food Safety and Standards Authority of India (FSSAI) through its Health Supplements and Nutraceuticals Regulations, notified in December 2016 and made applicable from January 1, 2018.A comprehensive order issued by the Maharashtra Food and Drug Administration (FDA) on November 20 has now set out a detailed compliance and enforcement framework for businesses dealing in these products in the state."""
dis={}
lis=paragraph.split()
for i in lis:
    if i not in dis:
        dis[i]=1
    else:
        dis[i]+=1
print(dis)        

max_value=0
max_key=None
for key,value in dis.items():
    if max_value<value:
        max_value=value
        max_key=key
print(max_key,":",max_value)        

        













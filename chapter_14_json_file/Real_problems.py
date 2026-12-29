# Student Management System: Store, display, search, update, and delete student records using a JSON file.
# import json
# import os
# while True:
#     print("1.Store student details")
#     print("2.Display student details")
#     print("3.Search student details")
#     print("4.Update student details")
#     print("5.Delete student details")
#     print("6.Exit")

#     choice=input("Enter your choice :-")
#     if choice=='1':
#         filename="student2.json"
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             user=[]
#         else:
#             try:
#                 with open("student2.json","r") as file:
#                     user=json.load(file)
#             except json.JSONDecodeError :
#                 user=[]
#         roll=input("Enter student roll number:-")

#         student={
#             "roll":roll,
#             "name":input("Enter student name :-"),
#             "course":input("Enter student course:-")
#         }
#         found=False
#         for i in user:
#             if i["roll"]==roll:
#                 found=True
#                 break
#         if found:
#             print("Entered student roll number is already exist! please try another one!")

#         else:
#             user.append(student)

#             with open("student2.json","w") as file:
#                 json.dump(user,file,indent=4)

#             print("Successfully Added student information!")

#     elif choice=='2':
#         filename="student2.json"
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             print("No Recode available!")
#         else:
#             with open("student2.json","r") as file:
#                 data=json.load(file)
            
#             for i in data:
#                 print(f"Roll number : {i["roll"]}")    
#                 print(f"Student Name : {i["name"]}")    
#                 print(f"Course : {i["course"]}")
#                 print("---------------------------------")
#             print("Successfully display all student recodes!")

#     elif choice=='3':
#         roll=input("Enter student roll number:-")
#         filename="student2.json"
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             print("No Recode available!")
#         else:
#             with open("student2.json","r") as file:
#                 data=json.load(file)

#             found=False
#             for i in data:
#                 if i["roll"]==roll:
#                    print(f"Roll number : {i["roll"]}")    
#                    print(f"Student Name : {i["name"]}")    
#                    print(f"Course : {i["course"]}")
#                    found=True
#                    break
#             if found:
#                 print("successfully search student!")
#             else:
#                 print("student NOt found")

#     elif choice=='4':
#         roll=input("Enter student roll number:-")
#         filename="student2.json"
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             print("No Recode available!")
#             continue
#         else:
#             with open("student2.json","r") as file:
#                 data=json.load(file)                                                                
#         found=False
#         for i in data:
#             if i["roll"]==roll:
#                 found=True
#                 break
#         if found:    
#             while True:
#                 print("1.Update name")
#                 print("2.Update course")
#                 print("3.Exit")
#                 choice=input("Enter your choice:-")
#                 if choice=='1':
#                     new_name=input("Enter your correct name:-")
#                     i["name"]=new_name
#                     print("Name Updated successfully!")
#                 elif choice=='2':
#                     new_course=input("Enter your new course!")
#                     i["course"]=new_course
#                     print("Course Updated successfully")
#                 elif choice=='3':
#                     print("successfully Updated student information!")
#                     break
#                 else:
#                     print("Invalid choice please choose between 1 or 2")
#                     continue
#             with open("student2.json","w") as file:
#                 json.dump(data,file,indent=4)
#             print("Updated in json file!")
                
#         else:
#             print("Student Recoden Not found!")

#     elif choice=='5':
#         roll=input("Enter student roll number:-")
#         filename="student2.json"
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             print("No Recode available!")
#         else:
#             with open("student2.json","r") as file:
#                 data=json.load(file) 

#             found=False  
#             for i in data:
#                 if i["roll"]==roll:
#                     data.remove(i)
#                     found=True
#                     break

#             if found:
#                 with open(filename,"w") as file:
#                     json.dump(data,file,indent=4)

#                 print(f"successfully Deleted student {roll} ! ")

#             else:
#                 print("Student Not Found!")

#     elif choice=='6':
#         print("Thank You For Visiting ous!")
#         break            

                                    





# Employee Management System: Store employee ID, name, department, and salary in JSON and search employees by ID.
# import json
# import os

# def add_emp():
#     filename="employee.json"
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         data=[]
#     else:
#         try:
#             with open("employee.json","r") as file:
#                 data=json.load(file)
#         except json.JSONDecodeError:
#             data=[]

#         emp_id=input("Enter Employee id:-")
#         employee={
#             "emp_id": emp_id,
#             "emp_name":input("Enter employee name:-"),
#             "dempartment":input("Enter department:-"),
#             "salary":int(input("Enter salary:-"))
#         }
#         found=False
#         for i in data:
#             if i["emp_id"]==emp_id:
#                 found=True
#                 break
#         if found:
#             print("Employee id already exist in data please try another")
#         else:
#             data.append(employee)

#         with open("employee.json","w") as file:
#             json.dump(data,file,indent=4)

#         print("Employee information added successfully!")        
    

# def display_emp():
#     filename="employee.json"
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         print("No Data Available in employee file !")
#     else:
#         with open("employee.json","r") as file:
#             data=json.load(file)

#         for i in data:
#             print(f"Employee Id :- {i["emp_id"]}")    
#             print(f"Employee Name :- {i["emp_name"]}")    
#             print(f"Employee Department :- {i["department"]}")    
#             print(f"Employee salary :- {i["salary"]}")    
#             print("-_____________________________________-")

#         print("Successfully Display all employee details !")
            


# def search():
#     filename="employee.json"
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         print("No Data Available in employee file !")
#     else:
#         emp_id=input("Enter Employee Id:-")
#         with open("employee.json","r") as file:
#             data=json.load(file)

#         found=False    
#         for i in data:
#             if i["emp_id"]==emp_id:
#                 print(f"Employee Id :- {i["emp_id"]}")    
#                 print(f"Employee Name :- {i["emp_name"]}")    
#                 print(f"Employee Department :- {i["department"]}")    
#                 print(f"Employee salary :- {i["salary"]}")    
#                 print("-_____________________________________-") 
                
#                 found=True
#                 break
#         if found:
#             print(f"Employee Details of emp_id {i["emp_id"]} ")
#         else:
#             print(f"Employee id:-{emp_id} Details not found !")



# def update_emp():
#     filename="employee.json"
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         print("No Data Available in employee file !")
#     else:
#         emp_id=input("Enter empoyee id:-")
#         with open("employee.json","r") as file:
#             data=json.load(file)

#         found=False    
#         for i in data:
#             if i["emp_id"]==emp_id:
#                 found=True
#                 break
#         if found:
#             while True:
#                 print("1.Update Employee name")    
#                 print("2.Update Employee dempartment")    
#                 print("3.Update Employee salary")
#                 print("4.Exit")

#                 choice=input("Enter your choice:-")
#                 if choice=='1':
#                     new_name=input("Enter Employee correct name:-")
#                     i["emp_name"]=new_name

#                 elif choice=='2':
#                     new_depart=input("Enter new department of employee:-")
#                     i["department"]=new_depart
#                 elif choice=='3':
#                     new_salary=int(input("Enter Employee new salary:-"))
#                     i["salary"]=new_salary
#                 elif choice=='4':
#                     print("Thank You for updating information !")
#                     break
#                 else:
#                     print("Please choose valid number between 1 to 4 !")
#                     continue

#             with open("employee.json","w") as file:
#                 json.dump(data,file,indent=4)

#             print("Successfully Updated information of employee !")


                        

# def remove_emp():
#     filename="employee.json"
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         print("NO recodes availble in employee file ")
#     else:
#         with open("employee.json","r") as file:
#             data=json.load(file)

#         emp_id=input("Enter Employee Id:-")
#         for i in data:
#             if i["emp_id"]==emp_id:
#                 data.remove(i)
#                 break

#         print(f"Employee id:- {emp_id} Details successfully removed ")

#         with open("employee.json","w") as file:
#             json.dump(data,file,indent=4)        



# while True:
#     print("1.Add employee ")
#     print("2.Display all employee details ")
#     print("3.Search a employee details")
#     print("4.Update a employee details ")
#     print("5.Remove a employee details ")
#     print("6.Exit")

#     choice=input("Enter Your choice:-")
#     if choice=='1':
#         add_emp()
#     elif choice=='2':
#         display_emp()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         update_emp()
#     elif choice=='5':
#         remove_emp()
#     elif choice=='6':
#         print("Thank You For Visiting employee managment system!")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 6 !")





# import json
# import os

# filename="employee.json"
# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     else:
#         try:
#             with open("employee.json","r") as file:
#                 data=json.load(file)
#                 return data
#         except json.JSONDecodeError:
#             return []
        
    
# def save(data):
#     with open("employee.json","w") as file:
#         json.dump(data,file,indent=4)

    
# def add_emp():
#     data=load()
#     emp_id=input("Enter employee Id:-")
#     employee={
#         "emp_id":emp_id,
#         "name":input("Enter employee name:-"),
#         "department":input("Enter employee Department:-"),
#         "salary":int(input("Enter employee salary:-"))
#     }
#     found=False
#     for i in data:
#         if i["emp_id"]==emp_id:
#             found=True
#             break

#     if found:
#         print("Employee id already exist please try another one !")
#     else:
#         data.append(employee)
#         save(data)
#     print("Successfully Added information !")        
            
# def display_emp():
#     data=load()
#     if not data:
#         print("NO Recodes In employee ")
#         return
#     for i in data:
#         print(f"Employee Id :- {i['emp_id']}")    
#         print(f"Employee Name :- {i['name']}")    
#         print(f"Employee Department :- {i['department']}")    
#         print(f"Employee salary :- {i['salary']}")    
#         print("-_____________________________________-")

#     print("Successfully Display all employee details !")
# def search():
#     data=load()
#     emp_id=input("Enter employee id:-")
    
#     for i in data:
#         if i["emp_id"]==emp_id:
#             print(f"Employee Id :- {i["emp_id"]}")    
#             print(f"Employee Name :- {i["emp_name"]}")    
#             print(f"Employee Department :- {i["department"]}")    
#             print(f"Employee salary :- {i["salary"]}")    
#             print("-_____________________________________-")
#             print(f"All information about Employee id:-{emp_id}")
#         else:
#             print("No Recode Found !")            
# def update():
#     data=load()
#     emp_id=input("Enter employee id:-")
#     found=False
#     for i in data:
#         if i["emp_id"]==emp_id:
#             found=True
#             break
#     if found:
#         while True:
#             print("1.Updata Employee name")    
#             print("2.Updata Employee department")    
#             print("3.Updata Employee salary")
#             print("4.Exit")

#             choice=input("Enter your choice:-")
#             if choice=='1':
#                 new_name=input("Enter correct name:-")
#                 i["name"]=new_name
#             elif choice=='2':
#                 new_dept=input("Enter new department:-")
#                 i["department"]=new_dept
#             elif choice=='3':
#                 new_salary=int(input("Enter new salary of this employee:-"))
#                 i["salary"]=new_salary
#             elif choice=='4':
#                 print("Thank you for updating information !")
#                 break
#             else:
#                 print("Please select your choice between 1 to 4 !")
#                 continue
#     save(data)
#     print("Successfully Updated Information of Employee !")        
    
# def remove():
#     data=load()
#     emp_id=input("Enter Employee id:-")
#     found=False
#     for i in data:
#         if i["emp_id"]==emp_id:
#             found=True
#             break
#     if found:
#         data.remove(i)
#     else:
#         print("Employee recode Not found !")
#     save(data)
#     print(f"successfully remove {emp_id} details !")        

# while True:
#     print("1.Add employee ")
#     print("2.Display all employee details ")
#     print("3.Search a employee details")
#     print("4.Update a employee details ")
#     print("5.Remove a employee details ")
#     print("6.Exit")

#     choice=input("Enter Your choice:-")
#     if choice=='1':
#         add_emp()
#     elif choice=='2':
#         display_emp()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         update()
#     elif choice=='5':
#         remove()
#     elif choice=='6':
#         print("Thank You For Visiting employee managment system!")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 6 !")



            


# Contact Book: Store names, phone numbers, and email addresses in a JSON file.?
# import os
# import json

# filename="contact.json"
# while True:
#     print("1.Add contact")
#     print("2.Display all saved contact")
#     print("3.Search contact")
#     print("4.Update contact")
#     print("5.Remove contact")
#     print("6.Exit")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         if not os.path.exists(filename) or os.path.getsize(filename)==0:
#             data=[]
#         else:
#             try:
#                 with open("contact.json","r") as file:
#                     data=json.load(file)
#             except json.JSONDecodeError:
#                 data=[]
#         phone=int(input("Enter your 10 digit phone number:-"))
#         contact={
#             "phone_no":phone,
#             "name":input("Enter name:-"),
#             "email":input("Enter email address:-")
#         }
#         found=False
#         for i in data:
#             if i["phone_no"]==phone:
#                 found=True
#                 break
#         if found:
#             print("Enterd number already exist !")
#         else:
#             data.append(contact)

#         with open("contact.json","w") as file:
#             json.dump(data,file,indent=4)

#         print("successfully added contact info. !")

#     elif choice=='2':
#        if not os.path.exists(filename) or os.path.getsize(filename)==0:
#            print("No Data Available in contact file !")
#        else:
#            with open("contact.json","r") as file:
#                data=json.load(file)

#            for i in data:
#                print(f"Phone number:-{i['phone_no']}")
#                print(f"Name:-{i['name']}")
#                print(f"email:-{i['email']}")
#                print("____________________________________")

#            print("All contact information Displayed !")

#     elif choice=='3':
#        if not os.path.exists(filename) or os.path.getsize(filename)==0:
#            print("No Data Available in contact file !")
#        else:
#            with open("contact.json","r") as file:
#                data=json.load(file)

#        name=input("Enter Name:-")
#        for i in data:
#            if i["name"]==name:
#                print(f"Phone number:-{i['phone_no']}")
#                print(f"Name:-{i['name']}")
#                print(f"email:-{i['email']}")
#                print("____________________________________")               
#            else:
#                print("Recode Not Found !")
#     elif choice=='4':
#        if not os.path.exists(filename) or os.path.getsize(filename)==0:
#            print("No Data Available in contact file !")
#        else:
#            with open("contact.json","r") as file:
#                data=json.load(file)

#            name=input("Enter name:-")
#            found=False
#            for i in data:
#                if i["name"]==name:
#                    found=True
#                    break
#            if found:
#                while True:
#                    print("1.Update name")
#                    print("2.Update email")
#                    print("3.Exit")
       
#                    choice=input("Enter Your choice:-")
#                    if choice=='1':
#                        new_name=input("Enter correct name:-")
#                        i["name"]=new_name
#                    elif choice=='2':
#                        new_email=input("Enter your new email address:-")
#                        i["email"]=new_email
#                    elif choice=='3':
#                        print("Thank You for updating info !")
#                        break
#                    else:
#                        print("Invalid choice please choose between 1 to 3 !")
#                        continue
#                with open("contact.json","w") as file:
#                    json.dump(data,file,indent=4)
#                print("Successfully Update contact number !")

#     elif choice=='5':
#        if not os.path.exists(filename) or os.path.getsize(filename)==0:
#            print("No Data Available in contact file !")
#        else:
#            with open("contact.json","r") as file:
#                data=json.load(file)

#            name=input("Enter name :-")
#            found=False
#            for i in data:
#                if i["name"]==name:
#                    data.remove(i)
#                    found=True
#                    break
#            if found:
#                print(f"successfully remove contact infor of {name}")
#            else:
#                print("not found ")

#            with open("contact.json","w") as file:
#                json.dump(data,file,indent=4)

#     elif choice=='6':
#         print("Thank YOu for visitng contact Book !")
#         break
#     else:
#         print("Invaild choice please choose between 1 to 6 !")                               
                   
                   
                               





# Using function for contact book program
# import json
# import os

# filename="contact.json"
# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     else:
#         try:
#             with open("contact.json","r") as file:
#                 data=json.load(file)
#                 return data
#         except json.JSONDecodeError:
#             print("Invalid json contant !")
#             return []
# def save(data):
#     with open("contact.json","w") as file:
#         json.dump(data,file,indent=4)

# def add():
#     data=load()
#     name=input("Enter your name:-")
#     contact={
#         "phone_no":input("Enter your 10 digit phone number:-"),
#         "name":name,
#         "email":input("Enter your email address:-")
#     }
#     found=False
#     for i in data:
#         if i["name"]==name:
#             found=True
#             break
#     if found:
#         print("Contact name already exist please try another !")
#     else:
#         data.append(contact)
#         save(data)
#         print("Contact info successfully saved !")    
# def display():
#     data=load()
#     for i in data:
#         print(f"Phone number:-{i['phone_no']}")
#         print(f"Name:-{i['name']}")
#         print(f"email:-{i['email']}")
#         print("____________________________________")
#     print("All contact information Displayed !")        
# def search():
#     data=load()
#     name=input("Enter contact name:-")
#     found=False
#     for i in data:
#         if i["name"]==name:
#             found=True
#             break
#     if found:
#         print(f"Phone number:-{i['phone_no']}")
#         print(f"Name:-{i['name']}")
#         print(f"email:-{i['email']}")
#         print("____________________________________")
#     else:
#         print("Contact Recode not found !")    

# def update():
#     data=load()
#     name=input("Enter contact name:-")
#     found=False
#     for i in data:
#         if i["name"]==name:
#             found=True
#             break
#     if found:
#         while True:
#             print("1.Update name")
#             print("2.Update email")
#             print("3.Exit")
#             choice=input("Enter Your choice:-")
#             if choice=='1':
#                 new_name=input("Enter correct name:-")
#                 i["name"]=new_name
#             elif choice=='2':
#                 new_email=input("Enter your new email address:-")
#                 i["email"]=new_email
#             elif choice=='3':
#                 print("Thank You for updating info !")
#                 break
#             else:
#                 print("Invalid choice please choose between 1 to 3 !")
#                 continue
#         save(data)
#         print("Successfully save updated information !")        
#     else:
#         print("Recode Not found !")
                         
# def remove():
#     data=load()
#     name=input("Enter contact name:-")
#     found=False
#     for i in data:
#         if i["name"]==name:
#             found=True
#             break
#     if found:
#         data.remove(i)
#         print(f"successfully removed contact infor {i['name']}")
#         save(data)
#     else:
#         print("Recode not Found !")        



# while True:
#     print("1.Add contact")
#     print("2.Display all saved contact")
#     print("3.Search contact")
#     print("4.Update contact")
#     print("5.Remove contact")
#     print("6.Exit")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         add()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         update()
#     elif choice=='5':
#         remove()
#     elif choice=='6':
#         print("Thank You for visiting contact book application !")
#         break
#     else:
#         print("Invailid choice please choose between 1 to 6 !")







# # Inventory Management: Store product IDs, names, prices, and quantities. Update stock after a sale.
# import os
# import json

# filename="inventory_management.json"
# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
    
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,list):
#                 return data
#             else:
#                 return []
        
#     except json.JSONDecodeError:
#         print("Invaild json data in file !")
#         return []
#     except FileNotFoundError:
#         print("Not found file Now")
#         return []
        
# def save(data):

#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)

# def store():
#     data=load()
#     id=input("Enter product id:-")
#     product={
#         "product_id":id,
#         "name":input("Enter product name:-"),
#         "price":int(input("Enter product price:-")),
#         "quantity":int(input("Enter product quantity:-"))
#     }
#     found=False
#     for i in data:
#         if i["product_id"]==id:
#             found=True
#             break
#     if found:
#         print("This product already exist !")
#     else:
#         data.append(product)
#         save(data)
#         print("Successfully Stored product !")

# def display():
#     data=load()
#     if not data:
#         print("No Recode here !")
#     else:
#         for i in data:
#             print(f"Product ID:- {i['product_id']}")
#             print(f"Product Name:- {i['name']}")
#             print(f"Product price:- {i['price']}")
#             print(f"Product Quantity:- {i['quantity']}")
#             print("_______+____________+____________+______")
#         print("All product Details have been displayed !")

# def search():
#     data=load()
#     id=input("Enter product id:-")
#     found=False
#     for i in data:
#         if i["product_id"]==id:
#             found=True
#             break
#     if found:
#         print(f"Product ID:- {i['product_id']}")
#         print(f"Product Name:- {i['name']}")
#         print(f"Product price:- {i['price']}")
#         print(f"Product Quantity:- {i['quantity']}")
#         print("_______+____________+____________+______")
#         print(f"Found details of {i['product_id']}")
#     else:
#         print(f"product Id {id} Not Found !")    
            
# def update():
#     data=load()
#     id=input("Enter product id :-")
#     found=False
#     for i in data:
#         if i["product_id"]==id:
#             found=True
#             break
#     if found:
#         while True:
#             print("1.Update product name")    
#             print("2.Update product price")    
#             print("3.Update product quantity")    
#             print("4.Exit")

#             choice=input("Enter your choice:-")
#             if choice=='1':
#                 new_name=input("Enter product new name:-")
#                 i["name"]=new_name
#             elif choice=='2':
#                 new_price=int(input("Enter new price:-"))
#                 i["price"]=new_price
#             elif choice=='3':
#                 new_quantity=int(input("Enter new quantity :-"))
#                 i["quantity"]=new_quantity
#             elif choice=='4':
#                 print("Thnak your for Updating !")
#                 break
#             else:
#                 print("Invalid choice please choose between 1 to 4")
#         save(data)
#         print("Successfully saved Updates !")
#     else:
#         print(f"No Recodes found of Product Id :-{id}")            
# def sale_product():
#     data=load()
#     id=input("Enter product id:-")
#     found=False
#     for i in data:
#         if i["product_id"]==id :
#             found=True
#             break
#     if found :
#         sele=int(input("Enter product quantity you want to buy:-"))
#         if sele<=0:
#             print("Please enter valid quantity !")
#         elif i["quantity"]>=sele:
#             print(f"you successfully buy product :-{i['name']}")
#             i["quantity"]-=sele
#             save(data)
#         else:
#             print("Insufficient quantity ! product is not available now ")
#     else:
#         print(f"product {id} not found !")    


# while True:
#     print("1.Store product")
#     print("2.Display All product")
#     print("3.Search product")
#     print("4.Update a product")
#     print("5.Sale a product")
#     print("6.Exit")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         store()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         update()
#     elif choice=='5':
#         sale_product()
#     elif choice=='6':
#         print("Thank You for visiting shoup !")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 5 !")







# # Library Management: Store book details and availability in JSON. Implement issue and return operations.
# import os
# import json

# filename="library_managment.json"
# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,list):
#                 return data
#             else:
#                 return []
#     except json.JSONDecodeError:
#         print("Invalid json format !")
#         return []
#     except FileNotFoundError:
#         return []
# def save(data):
#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)

# def add():
#     data=load()
#     id=input("Enter book id:-")
#     book={
#         "book_id":id,
#         "name":input("Enter book name:-"),
#         "author":input("Enter book author name:-"),
#         "availability":True
#     }
#     found=False
#     for i in data:
#         if i["book_id"]==id:
#             found=True
#             break

#     if found:
#         print(f"book id {id} already exist !")
#     else:
#         data.append(book)
#         save(data)
#         print("Successfully Added book information !")    
# def display():
#     data=load()
#     if not data:
#         print("No Recodes available in file !")
#     else:
#         for i in data:
#             print(f"Book Id:-{i['book_id']}")
#             print(f"Book Name:-{i['name']}")
#             print(f"Book author:-{i['author']}")
#             print(f"Book availability:-{i['availability']}")
#             print("_________+__________+___________+_____________")
#         print("successfully display all details  !")    
# def search():
#     data=load()
#     id=input("Enter your id:-")
#     found=False
#     for i in data:
#         if i["book_id"]==id:
#             found=True
#             break
#     if found:
#             print(f"Book Id:-{i['book_id']}")
#             print(f"Book Name:-{i['name']}")
#             print(f"Book author:-{i['author']}")
#             print(f"Book availability:-{i['availability']}")
#             print("_________+__________+___________+_____________")
#     else:
#         print(f"Recode Not Found ! of book id:-{id}")             
# def issue_book():
#     data=load()
#     found=False
#     id=input("Enter Book Id:-")
#     for i in data:
#         if i["book_id"]==id and i["availability"]:
#             found=True
#             break
#     if found:
#         print(f"Book id:-{i['book_id']} and {i['name']} issued successfully !")
#         i["availability"]=False
#         save(data)
#     else:
#         print("Book Not available right now !")    

# def return_book():
#     data=load()
#     found=False
#     id=input("Enter Book Id:-")
#     for i in data:
#         if i["book_id"]==id and not i["availability"]:
#             found=True
#             break
#     if found:
#         print(f"Book {i['name']} Returned successfully !")
#         i["availability"]=True
#         save(data)
#     else:
#         print("Book already available !")    



# while True:
#     print("1.Add book")
#     print("2.Display all book")
#     print("3.Search book")
#     print("4.Issue book")
#     print("5.Return book")
#     print("6.Exit")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         add()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         issue_book()
#     elif choice=='5':
#         return_book()
#     elif choice=='6':
#         print("Thank You For Visiting Library Managment System !")
#         break
#     else:
#         print("Invaild choice please choose between 1 to 6 !")








# # Expense Tracker: Store daily expenses in JSON and calculate total monthly expenses.
# import os
# import json
# from datetime import datetime

# filename="Expence_tracker.json"

# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,list):
#                 return data
#             else:
#                 return []
#     except json.JSONDecodeError:
#         print("Invaild json formatk !")
#         return []
#     except FileNotFoundError:
#         return []
    

# def save(data):
#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)

# def add():
#     data=load()
#     while True:
#         expense_date=input("Enter date [dd-mm-yy]:-")
#         try:
#             datetime.strptime(expense_date, "%d-%m-%Y")                           # Y=four digit year like[2025,2026,2027]
#             break                                                                 # y=two digit year like[24,25,26,27]
#         except ValueError:
#             print("Invalid data please Enter valid date formate !")
#     expense={
#         "date":expense_date,
#         "amount":int(input("Enter amount :-")),
#         "discription":input("Discribe which on you expend your money:-")
#     }
#     data.append(expense)
#     save(data)
#     print("Successfully Added your Expenses !")

# def view():
#     data=load()
#     if not data:
#         print("No Recode available now !")
#     else:
#         for i in data:
#             print(f"Date :-{i['date']}")
#             print(f"Amount :-{i['amount']}")
#             print(f"Discription :-{i['discription']}")
#             print("________+______+______+_______+_____")
#         print("Succuessfully Display all your expenses !")    
# def calculate_total():
#     data=load()
#     if not data:
#         print("Nothing in there !")
#     else:
#         try:
#             found=False
#             monthly_amount=0
#             month=int(input("Enter only month [01 to 12] between [01 to 12]:-"))
#             year=int(input("Enter only year (e.x = 2026):-"))
#             if 1<= month <=12 :
#                 for i in data:
#                     data_odj=datetime.strptime(i["date"],"%d-%m-%Y")
                    
#                     if data_odj.month==month and data_odj.year==year:
#                         monthly_amount+=i["amount"]
#                         found=True
                        
#                 if found:
#                     print(f"Your Total Expend in month {month} is:-{monthly_amount}")
#                 else:
#                     print(f"No Expend Amount in this {month} month !")
#             else:
#                 print("Please Enter valid Month between 1 to 12 !")
#         except ValueError:
#             print("Please Enter valid integer value ")
#         except (IndexError,KeyError):
#             print("Invalid expence data found !")

# while True:
#     print("1.Add Expense")
#     print("2.view Expense")
#     print("3.Calculate Monthly Expense")
#     print("4.Exit")

#     choice=input("Enter your choice :-")
#     if choice=='1':
#         add()
#     elif choice=='2':
#         view()
#     elif choice=='3':
#         calculate_total()
#     elif choice=='4':
#         print("Thank You For Using Expense Tracker ! see you again ")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 4 !")









# # Login System: Store dummy user records in JSON and verify login credentials. (For real applications, never store plain-text passwords.)
# import json
# import os

# filename="Login_system.json"
# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,list):
#                 return data
#             else:
#                 return []
#     except json.JSONDecodeError:
#         print("Invaild json formate data !")
#         return []
#     except FileNotFoundError:
#         return []

# def save(data):
#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)

# def add_user():
#     data=load()
#     username=input("Enter username:-")
#     password=input("Enter password with text+numbers+special characters like (ex-xyz@1234):-")
#     registration={
#         "username":username,
#         "password":password
#     }
#     found=False
#     for i in data:
#         if i["username"]==username:
#             found=True
#             break

#     if found:
#         print("Username already exist ! please try another one")
#     else:
#         data.append(registration)
#         save(data)
#         print("Registarion Successfully completed Now you are able to login !")


# def login():
#     data=load()
#     username=input("Etner Your username:-")
#     password=input("Enter Your Password:-")
#     found=False
#     for i in data:
#         if i["username"]==username and i["password"]==password:
#             found=True
#             break
#     if found:
#         print(f"Welcome to the Login page Mr/Ms {username}")
#     else:
#         print("Username and Password Invalid please try another one !")



# while True:
#     print("1.Registration ")
#     print("2.Login ")
#     print("3.Exit ")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         add_user()
#     elif choice=='2':
#         login()
#     elif choice=='3':
#         print("Thank You for vising here ! see you next time ")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 3")








# # Quiz Application: Store questions, options, and correct answers in JSON and calculate the user's score.
# import json
# import os

# filename="qustion_sheet.json"

# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return []
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,list):
#                 return data
#             else:
#                 return []
#     except json.JSONDecodeError:
#         print("Invalid json formate !")
#         return []
#     except FileNotFoundError:
#         return []

# def save(data):

#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)

# def add_question():
#     data=load()
#     option=[]
#     qs=input("Enter Your quesion:-")
#     for i in range(1,5):
#         op=input(f"Enter your {i} option:-")
#         option.append(op)
#     question={
#         "question":qs,
#         "option":option,
#         "answer":input("Enter your answer of this question :-")
#     }
#     found=False
#     for i in data:
#         if i["question"].strip().lower()==qs.strip().lower():
#             found=True
#             break
#     if found:
#         print("Entered qestion already exist please try another one!")
#     else:
#         data.append(question)
#         save(data)
#         print("successfully added question !")    
    
# def display():
#     data=load()
#     score=0
#     if not data:
#         print("NO quiz available here !")
#     else:
#         for i in data:
            
#             print(f"question:-{i["question"]}")
#             for k in range(1,5):
#                 print(f"Option {k}:-{i["option"][k-1]}")
#             user_ans=input("Enter your answer:-")
#             if user_ans.strip().lower()==i["answer"].strip().lower():
#                 print("Correct answer")
#                 score+=1
#             else:
#                 print("Wrong answer")
#         print(f"Your score is:-{score}/{len(data)} ")    




# while True:
#     print("1.Add Question with options")
#     print("2.display All question")
#     print("3.Exit")         
#     choice=input("Enter Your choice:-")
#     if choice=='1':
#         add_question()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         print("Thank you for attending quiz !")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 3")         








# # Weather Data Manager: Store sample weather information in JSON and display temperature and humidity for a selected city
# import json
# import os

# filename="weather_manager.json"

# def load():
#     if not os.path.exists(filename) or os.path.getsize(filename)==0:
#         return {}
#     try:
#         with open(filename,"r") as file:
#             data=json.load(file)

#             if isinstance(data,dict):
#                 return data
#             else:
#                 return {}
#     except json.JSONDecodeError:
#         print("Invaild json data !")
#         return {}
#     except FileNotFoundError:
#         return {}
    

# def save(data):
#     with open(filename,"w") as file:
#         json.dump(data,file,indent=4)


# def add_info():
#     data=load()
#     city=input("Enter your city name:-")
#     found=False

#     for key,value in data.items():
#         if key==city.strip().title():
#             found=True
#             break
#     if found:
#         print(f"Entered {city} city is already have data about tempareture and humidity !")
#     else:
#         data[city]={
#             "tempareture":int(input("Enter tempareture:-")),
#             "huminity":int(input("Enter huminity:-"))
#         } 
#         save(data)
#         print(f"Successfully add information about :-{city}")


# def display():
#     data=load()
#     if not data:
#         print("NO Information about available right now !")
#     else:
#         city_info=input("Enter city :-")
#         for key,value in data.items():
#             if city_info.strip().title()==key.strip().title():
#                 print(f"{key} city Tempareture :-{value["tempareture"]} and Huminity:-{value["huminity"]}")
#                 break
#         else:
#             print(f"Not found Information about entered city :-{city_info}")


# while True:
#     print("1.Add Information ")
#     print("2.Display information about particualr city")
#     print("3.Exit")

#     choice=input("Enter your choice :-")
#     if choice=='1':
#         add_info()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         print("Thank You for visiting Weather Information website !")
#         break
#     else:
#         print("please Enter valid choice please choose between 1 to 3")









# Mini Project – To-Do List: Create a program that adds, views, updates, and deletes tasks using JSON file storage.



















































































































































                                      


        
            
# # Student Record Management: Create a program to store student names, roll numbers, and marks in a file and display all records.
# while True:
#     name=input("Enter student name:-")
#     roll=input("Enter student Roll nomber:-")
#     marks=input("Enter student marks:-")
#     with open("StudentRecode.txt","a") as file:
#         file.write(f"Student Name:-{name}\n")    
#         file.write(f"Student Roll nomber:-{roll}\n")    
#         file.write(f"Student Marks:-{marks}\n")  
    

#     choice=input("Do you want to add more student details:-(yes,no):-")
#     if choice.lower() != "yes":
#         break

# with open("StudentRecode.txt","r") as file:
#     print(file.read())     





# Employee Management: Create a program to store employee details in a file and search for an employee using their ID.
# def add_emp():
#     while True:
#         try:
#             emp_id=int(input("Enter employee Id:-"))
#             name=input("Enter Employee name:-")
#             dept=input("Enter Employee departement:-")
#             salary=int(input("Enter Employee salary:-"))
#         except ValueError:
#             print("Enter positive  integer:!")
#             continue
#         except Exception as e:
#             print(e)
#             continue

#         with open("EmployeeRecodes.txt","a") as file:
#             file.write(f"Employee Id:-{emp_id}\n")
#             file.write(f"Employee name:-{name}\n")
#             file.write(f"Employee department:-{dept}\n")
#             file.write(f"Employee salary:-{salary}\n")

#         choice=input("Do you want to add more employee details (yes/no):-")
#         if choice.lower() != "yes":
#             break

# def display():
#     try:
#         with open("EmployeeRecodes.txt","r") as file:
#             data=file.readlines()

#         if not data:
#             print("NO Recodes found in file")
#             return

#         print("\n________ALL EMPLOYEE RECODES_________")
#         for i in range(0,len(data),4):
#             print(f"Employee ID:-{data[i].strip()}")
#             print(f"Employee Name:-{data[i+1].strip()}")
#             print(f"Employee Department:-{data[i+2].strip()}")
#             print(f"Employee Salary:-{data[i+3].strip()}")
#             print("-----------------------------------")

#     except FileNotFoundError as e:
#         print("FIle not found !",e)


# def search():
#     emp_id=input("Enter Employee Id whose you want to all details:-")
#     try:
#         with open("EmployeeRecodes.txt","r") as file:
#             data=file.readlines()
#         found=False
#         for i in range(0,len(data),4):
#             if data[i].strip().split(":-")[1]==str(emp_id):
#                  print(f"{data[i].strip()}")
#                  print(f"{data[i+1].strip()}")
#                  print(f"{data[i+2].strip()}")
#                  print(f"{data[i+3].strip()}")

#                  found=True
#                  break
#         if not found:
#             print("Employee detail not found:!")

#     except FileNotFoundError:
#         print("File Not Found!")


# while True:
#     print("1.Add Employee details:")
#     print("2.Display All Employee:")
#     print("3.Search for particular Employee:")
#     print("4.Exits")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         add_emp()
#     elif choice=='2':
#         display()
#     elif choice=='3':
#         search()
#     elif choice=='4':
#         print("Thank You for reaching to us !")
#         break
#     else:
#         print("Please choice valid positive integer value 1 to 4 !")
    





# # Login System: Create a simple login system that stores usernames and passwords in a file and verifies login details. (Use dummy credentials only; real applications should hash passwords.)
# # with open("Login.txt","x") as file: 
#     #    file.write("______________Login page_____________")
# def registation():
#     with open("Login.txt","r") as file:
#         data=file.readlines()
#     name=input("Enter you username:-")
#     password=input("Enter your password:-")
#     if name in data:
#         print("Username already exist! please try another:")   
#     else:     
#         with open("Login.txt","a") as file:
#             file.write(f"username:-{name}\n")
#             file.write(f"password:-{password}\n")


# def UserLogin():
#     username=input("Enter you user name:-")               
#     password=input("Enter you password:-")
#     with open("Login.txt","r") as file:
#         data=file.readlines()
#     found=False    
#     for i in range(0,len(data),2):
#        user_id=data[i].strip().split(":-")[1]
#        pass_id=data[i+1].strip().split(":-")[1]
#        if user_id==username and pass_id==password:
#             print(f"{username}\n")
#             print(f"{password}\n")
#             print("Successfully login to page!")
#             break
#     else:
#         print("User Not exist!")            


# while True:
#     print("1.Add username and password")
#     print("2.Login to the page!")
#     print("3.Exit to page:!")

#     choice=input("Enter your choice :-")
#     if choice=='1':
#         registation()
#     elif choice=='2':
#         UserLogin()
#     elif choice=='3':
#         print("Thank You for visiting this page:!")
#         break
#     else:
#         print("Invalid choice please choice between 1 to 3")
                           





# def registration():
#     with open("Login.txt","a+") as file:
#         file.seek(0)
#         data=file.readlines()

#     username=[]
#     name=input("Enter your name:-")
#     password=input("Enter your password:-")
#     for i in range(0,len(data),2):
#         user=data[i].strip().split(":-")[1]
#         username.append(user)
#     if name in username:
#         print("Username already exist! please try another one:!")
#     else:
#         with open("Login.txt","a") as file:
#             file.write(f"username:-{name}\n")
#             file.write(f"password:-{password}\n")

#         print("The User successfully registred!")


# def login():
#     name=input("Enter your username:-")
#     password=input("Enter your password:-")
#     with open("Login.txt","r") as file:
#         file.seek(0)
#         data=file.readlines()
#     for i in range(0,len(data),2):
#         username=data[i].strip().split(":-")[1]    
#         pass_test=data[i+1].strip().split(":-")[1]
#         if username==name and password==pass_test:
#             print(f"Welcode {name} to website you successfully login!")
#             break
#         else:
#             print("Invalid Username and password !")

# while True:
#     print("1.Add username and password:")            
#     print("2.Login to page:")            
#     print("3.Exit to page:")
#     choice=input("Enter your choice :-")
#     if choice=='1':
#         registration()
#     elif choice=='2':
#         login()
#     elif choice=='3':
#         print("Thnak you for visiting this page:!")
#         break
#     else:
#         print("Invalid choice please choose between 1 to 3 !")            
                
     



# Contact Book: Create a contact book that stores names, phone numbers, and email addresses in a file.


















































































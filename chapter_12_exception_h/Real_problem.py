# ATM Simulation: Create an ATM program with deposit, withdrawal, balance checking, and custom exceptions.
# class ATM_operations(Exception):
#     pass

# Amount=int(input("Enter you Amount:-"))
# while True:
#     print("1.Deposit Amount:")
#     print("2.withdrawal Amount:")
#     print("3.Balance ckeck:")
#     print("4.Exit")
#     try:
#         operation=input("Enter number between 1 to 3:-")
#         if operation=='1':
#             deposit=int(input("Enter you deposite amount:-"))
#             Amount+=deposit
#             print(f"Amount {deposit} has been successfully deposite !")
#         elif operation=='2':
#             withdraw=int(input("Enter withdraw amount:-"))
#             new_amount=Amount
#             new_amount-=withdraw
#             if new_amount<0:
#                 raise ATM_operations("insufficiant balance to withdraw !")
#             else:
#                 print(f"{withdraw} has been successfully withdraw!")
#                 Amount-=withdraw
#         elif operation=='3':
#             print(f"You available balance is:  {Amount}")
#         elif operation=='4':
#             print("Thank You for visiting in bank:!")
#             break
#         else:
#             print("Please Enter number between 1 to 4 !")


#     except ATM_operations as e :
#         print(e)






# Student Registration: Handle duplicate student IDs using a custom exception.
# class Duplicate(Exception):
#     pass

# student={}
# while True:
#     print("1.Add student")
#     print("2.Update student data")
#     print("3.Remove student")
#     print("4.Display student table")
#     print("5.Exit")

#     choice=input("Enter you choice 1 to 5 :-")
#     if choice=='1':
#         Enroll=input("Enter Enrollment:-")
#         if Enroll in student:
#             raise Duplicate("Dublicate student Enrollement number :")
#         else:
#             name=input("Enter student name:-")
#             print(f"Successfully registared student {name}")
#             student[Enroll]=name
#     elif choice=='2':
#         Enroll=input("Enter student Enrollment number:-")
#         if Enroll in student:
#             new_name=input("Enter correct name:-")
#             student[Enroll]=new_name
#             print("Successfully update name of student")
#         else:
#             print("Student not found!")
#     elif choice=='3':
#         Enroll=input("Enter student Enrollment number:-")
#         if Enroll in student:
#             del Enroll
#             print("Successfully Remove a student")
#         else:
#             print("Student not found!")
#     elif choice=='4':
#         print("Here all registerd student:-",student)
#     elif choice=='5':
#         print("Thank You For Enrollved")
#         break
#     else:
#         print("Invalid input: please Enter between 1 to 5:")
        



# Online Shopping: Handle invalid product quantities, insufficient stock, and invalid prices
# class invalid_product(Exception):
#     pass
# product={}
# while True:
#     print("1.Add product name and quantity")
#     print("2.Update product name and quantity")
#     print("3.Remove product ")
#     print("4.Display all product")
#     print("5.Exit")

#     choice=input("Enter your choice:-")
#     if choice=='1':
#         pro_name=input("Enter Product name:-")
#         if pro_name in product:
#             print("Product name already exist!")
#         else:
#             try:
#                 quantity=int(input("Enter product quantity:-"))
#                 if quantity<0:
#                     raise invalid_product("Product quantity must be greater than to zero!")
#                 product[pro_name]=quantity
#                 print("product successfully Added!")
#             except invalid_product as e:
#                 print(e)
#     elif choice=='2':
#         pro_name=input("Enter product name:-")
#         if pro_name in product:
#             new_name=input("Enter new product name:-")
#             product[new_name]=product.pop(pro_name)
#             print("Successfully name updated!")
#         else:
#             print("product name not found!")
#     elif choice=='3':
#         pro_name=input("Enter product name:-")
#         if pro_name in product:
#             del pro_name
#         else:
#             print("Product name not found!")
#     elif choice=='4':
#         for key,value in product.items():
#             print(f"{key} : {value}")
#         else:
#             print("No data here!")
#     elif choice=='5':
#         print("Thank You for shoping!")
#         break
#     else:
#         print("Enter valid number between 1 to 5 :")

        

        

        
# # Bank Account: Create a BankAccount class with custom exceptions for invalid deposits and withdrawals.
# class BankAccount(Exception):
#     pass
# balance=0
# while True:
#     print("1.Deposite money")
#     print("2.withdrawals money")
#     print("3.Display balance")
#     print("4.Exit")
#     choice=input("Enter your choice :-")
#     if choice=='1':
#         try:
#             deposite=int(input("Enter Amount of deposite:-"))
#             if deposite<0:
#                 raise BankAccount("Deposite Amount must be greater than zero!")
#             else:
#                 balance+=deposite
#                 print(f"Deposite amount {deposite} has been successfully credit to bank Acount")
#         except (ValueError,BankAccount) as e:
#             print(e)
#     elif choice=='2':
#         total=balance
#         try:
#             withdraw=int(input("Enter withdraw money:-"))
#             if withdraw<0:
#                 raise ValueError("Please Enter withdraw money positive!")
#             else:
#                 total-=withdraw
#                 if total<0:
#                     raise BankAccount("Insufficient balance for withdraw")
#                 else:
#                     print(f"Successfully withdraw {withdraw} rupee!")
#                     balance-=withdraw
#         except (ValueError,BankAccount) as e:
#             print(e)
#     elif choice=='3':
#         print(f"Avalilable balance in your Account is:-{balance} rupee")
#     elif choice=='4':
#         print("Thank You for visiting on bank:")
#         break
#     else:
#         print("Invalid choice please select between 1 to 4")

        



# # Employee Salary System: Handle invalid salary input and raise an exception if salary is negative.
# class invalidInput(Exception):
#     pass

# employee={}
# while True:
#     print("1.Add employee")
#     print("2.Update employee name and salary")
#     print("3.Remove employee")
#     print("4.Display")
#     print("5.Exit")
#     choice=input("Enter your choice:-")
#     if choice=='1':
#         try:
#             name=input("Enter Empployee name:-")
#             salary=int(input("Enter Employee salary:-"))
#             if name in employee:
#                 print("Employee already exist")
#             else:
#                 if salary<=0:
#                     raise invalidInput("Employee salary must be greater than zero")
#                 else:
#                     employee[name]=salary
#         except (ValueError,invalidInput) as e:
#             print(e)
#     elif choice=='2':
#         name=input("Enter employee name:-")
#         if name in employee:
#             new_name=input("Enter new name ")
#             try:
#                 new_salary=int(input("Enter new salary:-"))
#                 if new_salary<0:
#                     raise invalidInput("Employee salary must be positive:")
#                 else:
#                     employee[new_name]=new_salary
#             except invalidInput as e :
#                 print(e)
#     elif choice=='3':
#         name=input("Enter employee name:-")
#         if name in employee:
#             del name
#         else:
#             print("Employee name not found:!")
#     elif choice=='4':
#         print("All Employee data is here")
#         for key,value in employee.items():
#             print(f"{key} : {value}")
#         if employee=={}:
#             print("No Data available Yet!")    
    
#     elif choice=='5':
#         print("Thank You for visiting bank !")
#         break
#     else:
#         print("Invalid choice please Enter Between 1 to 4")






# Number Guessing Game: Handle invalid input and give the user a limited number of attempts.
# import random

# number=random.randint(1,10)
# attempt=5
# print("Welcome to the Number Gussing game !")
# print("Guess a number between 1 to 10")
# print(f"You have {attempt} for guess a number")
# while attempt>0:
#     try:
#         guess=int(input("Guess a number:-"))
#         if guess<1 or guess>10:
#             print("Enter number between 1 to 10")
#             continue
#         elif guess==number:
#                 print("You choice correct number:")
#                 break
#         elif guess>number:
#               print("You choice Max value please choice less than")
#         else:
#              print("You choice is minimum please choice max value")
#     except ValueError:
#          print("Please inter integer value only:!")
        
#     attempt-=1    
#     print(f"You Remaining attempt is {attempt}")

# print(f"The correct number is :-{number}")        



# import random
# number=random.randint(1,10)
# attempt=3
# print("Welcome to the Number Guessing game")
# print(f"You have {attempt} attempt to guess the number")
# while True:
#     while attempt>0:
#         try:
#             guess_num=int(input("Guess the number between 1 to 10:-"))
#             if guess_num<0 or guess_num>10:
#                 print("Please Guess the number between 1 to 10")
#                 continue
    
#             elif guess_num==number:
#                 print("You won the match!")
#                 break
#             elif guess_num>number:
#                 print("Gussing number is greater pls choice less numger:")
#             else:
#                 print("Gussing number is less pls choice high numger:")
            
#         except ValueError:
#             print("Please Enter valid integer value!")
#         attempt-=1
#         print(f"You have reimaining chance {attempt}")    

#     print(f"Correct number is:-{number}")
#     play=input("Do you want to play again: so type:- yes:-")
#     if play=='yes':
#         attempt=3
#     else:
#         print("Thank you for playing ")
#         break

    
    




# API Request Simulation: Handle connection errors, timeouts, and invalid responses.
# import requests
# Database Connection Simulation: Handle connection failures and ensure resources are closed using finally.
# import random





# # Library Management System: Handle unavailable books, invalid member IDs, duplicate book entries, and return-related errors.
# student={}
# while True:
#     print("1.Add name and book")
#     print("2.Update in student name,book,branch")
#     print("3.Remove student")
#     print("4.Display all student")
#     print("5.Exit")
#     choice=input("Enter you choice:-")
#     if choice=='1':
#         try:
#             enroll=int(input("Enter you enrollement number:-"))
#             if enroll in student:
#                 print("Student already registerd !")
#             else:
#                 student[enroll]={
#                     "name":input("Enter your name:-"),
#                     "branch":input("Enter Your branch:-"),
#                     "book":input("Enter Book name:-")
#                 }
#         except ValueError:
#             print("Please Enter valid integer Enrollement number:")
#     elif choice=='2':
#         enroll=int(input("Enter Enrollement number:-"))
#         if enroll in student:
#             new=input("Enter new book for issue:-")
#             if new in student[enroll]["book"]:
#                 print("Already issued this book")
#             else:
#                 student[enroll]["book"]=new
#                 print("Successfully Issued book")
#         else:
#             print("Student Enrollement not found:!")
#     elif choice=='3':
#         enroll=int(input("Enter Enrollement number:-"))
#         if enroll in student:
#             del enroll
#         else:
#             print("Student enrollemnet not found:!")
#     elif choice=='4':
#         if student=={}:
#             print("No recode enter yet!")
#         else:     
#             print("All student:-",student)

#     elif choice=='5':
#         print("Thank You For Visiting in library !")
#         break
#     else:
#         print("Invalid choice please Enter choice between 1 to 5")


                



























































































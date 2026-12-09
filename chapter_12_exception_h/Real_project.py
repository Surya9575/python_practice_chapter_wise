# Create a calculator that handles division by zero and invalid input.
# try:
#     num_1=int(input("Enter a value:-"))
#     operation=input("+,-,*,/ :-")
#     num_2=int(input("Enter a value:-"))
#     if operation=='+':
#         print(num_1+num_2)
#     elif operation=='-':
#         print(num_1-num_2)
#     elif operation=='*':
#         print(num_1*num_2)
#     elif operation=='/':
#         if num_1 or num_2 ==0:
#             raise ZeroDivisionError("Can't divide by zero!")
#         else:
#             print(num_1/num_2)
#     else:
#         print("Invalid operation and number input:!")

# except ZeroDivisionError as e:
#     print(e)        
             



# Create a login system that raises a custom exception for incorrect credentials.
# class incorrect_credentials(Exception):
#     pass

# try:
#     user_name=input("Enter you user name:-")
#     password=input("Enter you password:-")
#     if user_name=="surya" and password=="Sury@2003":
#         print(f"You are login {user_name}!")
#     else:
#         raise incorrect_credentials("Incorrect username and password! -please try again!")

# except incorrect_credentials as e:
#     print(e)





# # Create a bank withdrawal system that handles insufficient balance.
# class insufficient_balance(Exception):
#     pass
# try:
#     balance=5000
#     withdraw=int(input("Enter Amount you want to withdraw:-"))
#     total=balance-withdraw
#     balance=total
#     if total<0:
#         raise insufficient_balance("Insufficient balance for this withdraw balance!")
#     else:
#         print(f"{withdraw} successfully withdraw")
#         print(f"Remaining balance {balance}")
# except insufficient_balance as e:
#     print(e)






# Create a program that accepts a list of numbers and handles invalid input while calculating the average.
# number=input("Enter a number with seperated by comma:-")
# lis=[]
# for i in number.split(","):
#     try:
#         value=float(i)
#         lis.append(value)
#     except ValueError:
#         print(f"Invalid input: {i}")

# if len(lis)>0:
#     average=sum(lis)/len(lis)
#     print("Valid numbers:",len(lis))
#     print("The average of list of number",average)
# else:
#     print("No valid number input!")        






# # Create a student marks management program that handles invalid marks and data types
# student={}
# name=input("Enter student name:-")
# subject=["hindi","english","maths","science","sanskrit"]
# mark={}
# for i in subject:
#     while True:
#         try:
#             marks=int(input(f"Enter {i} marks:-"))
#             if marks>=0 and marks<=100:
#                 mark[i]=marks
#                 break
#             else:
#                 print("Please Enter number between 0 to 100")
#         except ValueError:
#             print("Please Enter valid intiger number:")

# student[name]=mark
# print(student)
# average=0
# for key,value in student.items():
#     for i,j in value.items():
#         average+=j
# print("Average of marks:-",average/len(subject))        
    




# # Create a program that validates an email input and raises a custom exception for invalid email format.
# class invaidEmail(Exception):
#    pass
# def valid_email(email):
#    if not email:
#       raise invaidEmail("Email not be empty:")
#    if email.count("@")!=1:
#       raise invaidEmail("Email only have one @ not more:")
#    if " " in email:
#       raise invaidEmail("Email hanv not space :")
#    username,domain=email.split("@")
#    if not username or not domain:
#       raise invaidEmail("Username and domain connot be empty!")
#    if "." not in domain:
#       raise invaidEmail("Domain format invalid")
#    return True

# try:
#    email=input("Enter you email ID:-")
#    if valid_email(email):
#       print("Valid Email:-",email)
# except invaidEmail as e:
#    print("Invalid email formate: ",e) 





# # Create a program that handles invalid JSON data using json.JSONDecodeError.
# Create a program that handles invalid user input in a menu-driven application.
# Create a program that retries an operation up to three times if an exception occurs.
# for i in range(3):
#     try:
#         attempt=i+1
#         password=input("Enter you password:-")
#         if password=="surya":
#             print("You are login in website!")
#             break
#         else:
#             print(f"you have left attempt {3-attempt}")
#     except ValueError :
#         print("please try after some time !")
# else:
#     print("Your account is block please try after some time:!")






















































































































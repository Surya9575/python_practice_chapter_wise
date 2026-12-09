# Write a program using the raise keyword to generate a ValueError.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter a value:-"))
#     if a<0 or  b<0 :
#         raise ValueError("This is not valid integer!")
#     else:
#         print("Enterd value is :",a/b)
# except ZeroDivisionError as e:
#     print(e)





# # Write a program that raises an exception if the entered age is less than 18.
# try:
#     age=int(input("Enter your age:-"))
#     if age<18:
#         raise ValueError("You are not eligible for voting")
#     else:
#         print("You are eligible for vote:!")
# except Exception as e:
#     print(e)




# Create a custom exception named InvalidPasswordError
# class InvalidPasswordError(Exception):                  # custom our own exception named invalidPasswordError
#     pass
# try:
#     user_name=input("Enter your user_name:-")
#     password=input("Enter your password:-")
#     if user_name=="surya" and password=="1234":
#         print("you have login to desktop!")
#     else:
#         raise InvalidPasswordError("Invalid Password and username!")
# except InvalidPasswordError as e:
#     print(e)





# # Create a custom exception named InsufficientBalanceError for a bank account.
# class InsufficientBalanceError(Exception):
#     pass
# try:
#     Total_amount=5000
#     withdraw=int(input("Enter withdraw amount:-"))
#     if Total_amount-withdraw<0:
#         raise InsufficientBalanceError("Can't withdraw money becouse of insufficient balance Error!")
#     else:
#         print(f"withdraw money {withdraw} has been successfull!")
#         Total_amount=Total_amount-withdraw
#         print(f"Available balance is {Total_amount}")
# except InsufficientBalanceError as e:
#     print(e)






# # Create a custom exception named NegativeNumberError.
# class NegativeNumberError(Exception):
#     pass
# try:
#     num=int(input("Enter a value:-"))
#     if num>0:
#        print("Enterd value is :-",num)
#     else:
#         raise NegativeNumberError("Invalid input please Enter positive integer value:")
# except NegativeNumberError as e:
#     print(e)





# Write a program demonstrating exception propagation through multiple functions.
# def function_1():
#     print("inside of fuction 1:")
#     try:
#        result=10/0
#        print(result)
#     except ZeroDivisionError as e:
#         print("Can't divide by zero",e)
# def fuction_2():
#     print("Inside fuction 2:")
#     function_1()

# def function_3():
#     print("inside fuction 3:")
#     fuction_2()

# function_3()





# Write a program that re-raises an exception using raise.
# try:
#     a=int(input("Enter a value:-"))
#     print("This is your value:,",a)
# except ValueError:
#     print("Something went wrong!")
#     raise





# Write a program demonstrating nested try-except blocks.
# try:
#     print("Outer block is here:!")
#     try:
#         num=int(input("Enter value divided by:-"))
#         result=100/num
#         print(result)
#     except ValueError:
#         print("Enter valid positive integer value:")
#     except ZeroDivisionError:
#         print("con't divide by zero! Enter some other value")
# except Exception as e:
#     print("Outer Exception block:",e)

# print("Execution of nested blocks is completed")





# # Write a program that handles an exception inside a function and returns a suitable message.                                                                   
# def division():
#     try:
#        a=int(input("Enter a value:-"))
#        b=int(input("Enter a value:-"))
#        if b==0 or a==0:
#            raise ZeroDivisionError("Please Enter positive value without zero")
#        else:
#            print("Result",a/b)
#     except Exception as e:
#         print(e)
        
# division()






# Write a program that creates a custom exception for invalid marks (marks must be between 0 and 100).
# class InvalidMarks(Exception):
#     pass
# try:
#     marks=int(input("Enter marks between 0 to 100:-"))
#     if marks<0 or marks>100:
#         raise InvalidMarks("Please Enter valid marks between 0 to 100")
#     else:
#         print("Student marks is :-",marks)
# except InvalidMarks as e:
#     print(e)



















































































































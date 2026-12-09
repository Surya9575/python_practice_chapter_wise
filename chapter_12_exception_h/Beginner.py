# Write a Python program that handles a ZeroDivisionError when dividing two numbers.
# print(10/0)       # Rise exception by zeroDivisionError
# try :
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except:
#     print("Can't devide by zero or infinite value! ")




# Write a program that handles a ValueError when the user enters a non-numeric value.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except ValueError:
#     print("Please enter valid positive intiger value!")
# except ZeroDivisionError:
#     print("Can't divide by zero:!")





# # Write a program that handles a TypeError when adding an integer and a string.
# try:
#     a=input("Enter a value:-")
#     b=int(input("Enter b value:-"))
#     print(a+b)
# except ValueError:
#     print("Please enter valid positive intiger value!")
# except ZeroDivisionError:
#     print("Can't divide by zero:!")
# except TypeError:
#     print("Can't add or any operation between different data types!")






# # Write a program that handles an IndexError when accessing an invalid list index.
# lis=[1,2,3,4,5,6]
# try:
#     i=int(input("Enter index number 0 to 5:-"))
#     print(lis[i])
# except IndexError:
#     print("Please enter valid index according to range of index!")





# Write a program that handles a KeyError when accessing a missing dictionary key.
# student={
#     "name":"surya",
#     "age":23,
#     "course":"MCA"
# }
# try:
#     key=input("Enter key :-")
#     print(student[key])
# except KeyError:
#     print("Enterd key not int student list:!")






# Write a program that handles a NameError when accessing an undefined variable.
# try:
#     First_name=input("Enter your first name:-:")
#     Lase_name=input("Enter your last name:-")
#     print(full_name)
# except NameError:
#     print("Enterd value not defined!")





# Write a program using try-except to convert user input into an integer.
# try:
#     a=int(input("Enter value:-"))
#     print("Integer value:",a)
# except ValueError:
#     print("Not integer value please enter valid integer value!")




# Write a program that handles multiple exceptions using separate except blocks
# try:
#     a=int(input("Etner a value:-"))
#     b=int(input("Etner b value:-"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't divide by zero:!")
# except ValueError:
#     print("Please enter valid !")
# except TypeError:
#     print("Please enter integer datatype value!")
    




# Write a program using a general except block to handle unexpected exceptions.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except Exception as e:
#     print("Something unexpected exception occurs:",e)






# Write a program that displays a custom error message when an exception occurs
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except Exception as e:
#     print("Opps! something went wrong please check your input and try again:")










































































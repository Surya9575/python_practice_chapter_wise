# Write a program using try-except-else.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     result=a/b
# except ZeroDivisionError:
#     print("Can't divide by zero")
# except ValueError:
#     print("Enter valid integer value:")
# else:
#     print("Final result:-",result)




# # Write a program using try-except-finally.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     result=a/b
# except ZeroDivisionError:
#     print("Can't divide by zero")
# except ValueError:
#     print("Enter valid integer value:")
# else:
#     print("Final result:-",result)    
# finally:
#     print("The program execulte in the end:!")






# Write a program demonstrating that the finally block executes even when an exception occurs.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't divide by zero")
# finally:
#     print("Program execute and the end!")




# Write a program that catches multiple exceptions in a single except block.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except (ZeroDivisionError,ValueError):
#     print("Something went wrong please enter valid number:!")




# Write a program that displays the actual exception message using as.
# try:
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter b value:-"))
#     print(a/b)
# except Exception as e:
#     print("something went wrong:-",e)





# Write a program that handles FileNotFoundError when opening a file.
# try
#     a="file.txt"
    





# Write a program that handles AttributeError when calling a nonexistent method.
# try:
#     a=[1,2,3,4,5]
#     print(sum.a())
# except AttributeError as e:
#     print("This method not existed !",e)





# Write a program that handles ImportError when importing a module.
# try:
#     import xyz
#     a=int(input("Enter a value:-"))
#     b=int(input("Enter a value:-"))
#     print(xyz.sqrt(a*b))
# except ImportError as e:
#     print("Error!",e)





# Write a program that uses exception handling to validate a user's age.
# try:
    
#     age=int(input("Enter your age:-"))
#     if age==0:
#         raise ValueError("Age can't be zero !")
#     else:
#        print("Your age is :",age)
# except Exception as e:
#     print("Invalid age input",e)




















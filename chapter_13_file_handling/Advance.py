# Write a program to copy the contents of one file into another file.
# file1=open("student.txt","r")
# data=file1.read()
# file2=open("copy.txt","w")
# file2.write(data)
# file1.close()
# file2.close()
# print("File copies successfully!")




# # Write a program to rename a file using the os module.
# import os
# os.rename("copy.txt","new.txt")




# # Write a program to delete a file using the os module.
# import os
# os.remove("new.txt")
# print("File deleted successfuly!")




# # Write a program to create a new directory using the os module.
# import os
# os.mkdir("pythonPrograming")
# print("Successfully created new directory",os.getcwd())




# # Write a program to list all files and folders in a directory.
# import os
# try:
#     os.makedirs("python/programing/Examples")
#     print("successfully created list of folder and files!")
# except:
#     print("File is already exists")

# print(os.getcwd())


# import os 
# os.rmdir("pythonPrograming")
# # os.rmdir("python/programing/Example")




# Write a program to check whether a given path is a file or directory.
# import os

# path="student.txt"
# if os.path.isfile(path):
#     print("Give path is file !")
# elif os.path.isdir(path):
#     print("give path is folder/directory !")
# else:
#     print("File Not Exist!")





# Write a program to get the size of a file in bytes.
# import os

# path="student.txt"
# if os.path.isfile(path):
#     size=os.path.getsize(path)
#     print("Size of file in bytes is:-",size)
# else:
#     print("File is not Exist!")





# # Write a program to read a binary file using rb mode.
# file=open("student.txt","rb")
# data=file.read()
# print(data)
# file.close()





# Write a program to write binary data using wb mode.
# file=open("student.txt","wb")
# file.write(b"I am learning wirte binary mode in file system!")
# file.close()

# file=open("student.txt","r")
# print(file.read())





# Write a program to copy an image from one location to another using binary file handling.
# source = open("photo.jpg", "rb")
# destination = open("copy.jpg", "wb")
# data = source.read()
# destination.write(data)
# source.close()
# destination.close()

# print("Image copied successfully!")
























































































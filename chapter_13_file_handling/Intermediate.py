# # Write a program to demonstrate the difference between r, w, and a modes.
# while True:
#     print("1.Read a file")
#     print("2.write a file")
#     print("3.append some taxt in file")
#     print("4.Exit")
#     choice=input("Enter your choice:-")
#     if choice=='1':
#         file=open("student.txt","r")
#         data=file.readlines()
#         print(data)
#         file.close()
#         print("File Read Successfully!")
#     elif choice=='2':
#         line=input("Enter what you write in file:-")
#         file=open("student.txt","w")
#         file.writelines(line)
#         file.close()
#         print("In file write some txt successfully!")
#     elif choice=='3':
#         new_txt=input("Enter what you want to append in end of string!:-")
#         file=open("student.txt","a")
#         file.write(f"\n{new_txt}")
#         file.close()
#         print("Append text successfully !")
#     elif choice=='4':
#         print("Thank You for using file system!")
#         break
#     else:
#         print("Invalid input please enter between 1 to 4")






# # Write a program to demonstrate read and write mode (r+).
# file=open("student.txt","r+")
# data=file.read()
# print(data)
# file.write("\nHEllo once again!")
# file.close()

# file=open("student.txt","r")
# print(file.read())
# file.close()




# # Write a program to demonstrate write and read mode (w+).
# file=open("student.txt","w+")
# file.write("\nWe are now studing w+ fuction in file system")
# file.seek(0)                         # Move pointer back to start point 
# data=file.read()
# print(data)
# file.close()




# # Write a program to demonstrate append and read mode (a+).
# file=open("student.txt","a+")
# file.write("Hello Everyone now we are learing about appent with read mode!")
# file.seek(0)
# print(file.read())
# file.close()




# Write a program to check whether a file exists using the os module.
# import os

# file="student.txt"
# if os.path.isfile(file):
#     print("File exists!")
# else:
#     print("File NOT found!")





# Write a program to find the current file position using tell().
# file=open("student.txt","r")
# print("Current positin of pointer:-",file.tell())
# data=file.read(5)
# print("Data:",data)
# print("Now the position of pointer is:-",file.tell())
# file.close()





# # Write a program to change the file position using seek().
# file=open("student.txt","r")
# data=file.read(10)
# print("Data :-",data)
# print("Current pointer position:-",file.tell())
# file.seek(5)
# print("Using seek to change the pointer postion:-",file.tell())





# Write a program to count the total number of characters in a file.
# file=open("student.txt","r")
# data=file.read()
# print(data)
# # file.close()
# count=0
# for i in range(len(data)):
#     if data[i]==" ":
#         continue
#     else:
#         count+=1
# print("Total Numbers of characters in file is :-",count)        
# file.close()





# # Write a program to count the total number of lines in a file.
# file=open("student.txt","r")
# data=file.readlines()
# print(data)
# count=0
# for i in range(len(data)):
#     if data[i]==" ":
#         continue
#     else:
#         count+=1
# print("Total lines in file is:-",count)
# file.close()





# # Write a program to count the total number of words in a file.
# file=open("student.txt","r")
# data=file.read()
# lis=data.split()
# count=0
# for i in lis:
#     count+=1
# print(lis)
# print("Total words in file is:-",count)
# file.close()



























































































# with open("student_record.txt", "a") as file:
#     print(file.name)
#     print(file.mode)
#     print(file.readable())
#     print(file.writable())

# file = open("student_record.txt", "r")
# print(file.name)
# print(file.mode)
# print(file.readable())
# print(file.writable())
# print(file.closed)
# file.close()
# print(file.closed)

# with open("student_record.txt", "w") as file:
#     for i in range(5):
#         name = input("Enter student name: ")
#         age = input("Enter student age: ")
#         file.write(f"{name}{","}{age}\n")
# print("Student records saved successfully.")

# with open("student_record.txt") as file:
#     # result=file.read()
#     # result=file.readline()
#     result=file.readlines()
#     for line in result:
#         #or  map(lambda x: x.strip(), result)
#         print(line.strip())
    
# with open("student_record.txt") as file:
#     for line in file:
#         name = line.strip()
#         if name.startswith("R") or name.startswith("S"):
#             print(name)
 
 
 # TO SAVE THE INFORMATION OF A PARTICULAR FILE TO A NEW FILE.
 
# with open("student_record.txt", "r") as name:
#     name = name.read()
# with open("new.txt", "w") as m:
#     m.write(name)
# print("sucess")

# #to save the row number 1 and row number3 file to a new file using enumerate method.

# with open("student_record.txt", "r") as name:
#     lines = name.readlines()
# with open("new.txt", "w") as m:
#     for w, line in enumerate(lines, 1):
#         if w==1 or w==3:
#             m.write(line)
# print("sucess")

# with open("student_record.txt", 'r') as name:
#     lines=name.readlines()
# with open("new.txt", "w") as m:
#     for w, line in enumerate(lines, 1):
#         if w==1 or w==3:
#             m.write(line)
# print("saved sucessfully")

# #or ]
# count=1
# for i in file:
#     if i in [1,3]:
#         file2.write(1)
#     count+=1
        
        
# # # string to int
# # convert to str before writing only accept strint
# # #to read a file number.txt containtg 1 number per line, calculate the suqare of each number, and write the results to squired of each
# #   *remember to convert the string datat from the file into an int() before calculating.
# #   * convert the result back to a str() beffore writing, as files only accept strings.
  
# with open("number.txt", "r") as name:
#     with open("squared.txt", "w") as m:
#         for line in name:
#             number = int(line) 
#             square = number ** 2         
#             m.write(str(square)) 
# print("sucessfully completed")
    
# To print only the sutdent which student age is greater then 15

with open("student_record.txt", "r") as file,open("new_file.txt", "w") as newfile:
    for line in file:
        name, age = line.strip().split(",")
        if line:
            if int(age) > 15:
                 newfile.write(line)
print("sucess")
print(line)
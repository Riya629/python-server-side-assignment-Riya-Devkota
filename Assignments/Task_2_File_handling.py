#1. Create a program that takes a list of student names and stores them in a file.Then read the file and display the contents.
#Write student name to a file
num=int(input("Enter the number of students:"))
with open('Studentname.txt','w') as file:
    for i in range(num):
     name=input("Enter name of students:")
     file.write(name+"\n")
print("Records inserted sucessfully")


#Read student name from a file
with open('Studentname.txt','r') as file:
    print("Student name:")
    record=file.read()
    print(record)


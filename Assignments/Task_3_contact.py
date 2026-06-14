# Implement a program, to store student records(name,roll,marks,contact number) using a dictionary.
# provide menu option to add,search and display students.


Students = {}
while True:
    print("---Menu option---")
    print("1.ADD a  records----")
    print("2.Search for a records--")
    print("3.Display a records")
    print("4.Exit")
    print()

    Choice = int(input("Enter your choice::"))
    print()
   
#Adding records
    if Choice==1:
        num = int(input("Enter number of students to store records::"))
        for i in range(num):
            roll = int(input("Enter roll number:"))
            name = input("Enter name:")
            marks = int(input("Enter marks:"))
            contact = input("Enter contact:")
            print()
            Students[roll] = {"name": name, "marks": marks, "contact": contact}
        print("Added records successfully")
        print()
#Searching for a records           
    elif Choice==2:
        roll = int(input("Enter Roll No to search: "))
        if roll in Students:
            print("\nStudent Found:")
            print("Name:", Students[roll]["name"])
            print("Marks:", Students[roll]["marks"])
            print("Contact:", Students[roll]["contact"])
        else:
            print("Student not found!")
            print() 

#Displaying records of Students

    elif Choice==3:
        print("The students records are::")
        for key, value in Students.items():
            print("Roll:", key)
            print("Name:", value["name"])
            print("Marks:", value["marks"])
            print("Contact:", value["contact"])
            print()

#Exiting program
    elif Choice==4:
        print("Exiting program.....")
        break
        print()


#Develop  asimple oop-based python class student with atrributes like name,rollno and marks. Implement methods to input and display details

class Students:
    def input_details(self):
        self.name=input("Enter name of Student::")
        self.roll_no=int(input("Enter roll_no of student::"))
        self.marks=float(input("Enter marks of student::"))
    def display_details(self):
        print("Name:",self.name)
        print("Roll_no:",self.roll_no)
        print("Marks:",self.marks)
s=Students()
s.input_details()
s.display_details()
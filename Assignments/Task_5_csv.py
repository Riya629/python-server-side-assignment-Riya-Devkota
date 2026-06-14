#Write a python code to read from csv file of student marks and calculate average marks.
import csv
num=int(input("Enter number of students:"))
with open("Student_marks.csv","w",newline="") as file:
    writer=csv.writer(file)
    writer.writerow(["Name","Marks"])
    for i in range(num):
        name=input("Enter name:")
        marks=float(input("Enter marks:"))
        writer.writerow([name,marks])
print("Record inserted sucessfully")

#Reading from a file
total=0
count=0
with open("Student_marks.csv","r") as file:
    reader=csv.DictReader(file)
    for row in reader:
        total=total+float(row["Marks"])
        count+=1
Average_marks=total/count
print("Average Marks:",Average_marks)
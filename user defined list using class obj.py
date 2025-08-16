# searching an element on a user defined list
class Record():
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

list = []

#Entering Data
list.append(Record("Srijita", 187))
list.append(Record("Ashish", 56))


#taking data from user
n = int(input("Enter the number of Students :"))
for i in range(n):
    student_name = input("Enter the name of the student : ")
    roll = int(input("Enter roll number : "))

#appending the user datas to list
for i in range(n):
    list.append(Record(student_name, roll))

#printing the list od Datas
for obj in list:
    print(obj.name, obj.roll, sep=' -> ')

#printing desired data from list
print(" ")
print(list[1].name)
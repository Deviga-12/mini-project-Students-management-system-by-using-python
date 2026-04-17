students=[]
def add_students():
    roll=int(input("Enter your roll number:"))
    name=str(input("Enter your name :"))
    age=int(input("Enter your  age:"))
    course=str(input("Enter your course:"))
    student={"Roll":roll,
             "Name":name,
             "Age":age,
             "Course":course}
    students.append(student)
    print("students added successfully")
def view_students():
    if len(students)==0:
        print("No students found")
    else:
        for s in students:
            print(s)
def serach_stuednts():
    roll=int(input("Enter your roll number:"))
    for s in students:
        if s["Roll"]==roll:
            print("student found:",s)
            return
    print("students not found")
def update_students():
    roll=int(input("enter your roll number to update:"))
    for s in students:
        if s["Roll"]==roll:
            s["Name"]==str(input("Enter new name:"))
            s["Age"]=int(input("Enter New age:"))
            s["Course"]=str(input("Enter new course:"))
            print("students  updated successfully")
            return
        print("students not found")
def delete_student():
    roll=int(input("Enter your roll number:"))
    for s in students:
        if s["Roll"]==roll:
            students.remove(s)
            print("student deleted")
            return
    print("students not found")
def save_to_file():
    file=open("students.txt","w")
    for s in students:
        file.write(str(s)+"\n")
    file.close()
    print("data saved successfully")
while True:
    print("\n Student Management System")
    print("1.Add students")
    print("2.View Students")
    print("3.Search Students")
    print("4.Update Students")
    print("5.Delete Students")
    print("6.Save to File ")
    print("7.Exist")

    choice=int(input("Enter your choice:"))
    if choice==1:
        add_students()
    elif choice==2:
        view_students()
    elif choice==3:
        search_students()
    elif choice==4:
        update_students()
    elif choice==5:
        delete_students()
    elif choice==6:
        save_to_file()
    elif choice==7:
        print("Thank you ")
        break
    else:
        print("Invalid Choice")

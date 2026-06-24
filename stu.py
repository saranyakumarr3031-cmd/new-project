students = [
    {"roll": "101", "name": "Saranya", "age": "19"},
    {"roll": "102", "name": "Pandi", "age": "19"},
    {"roll": "103", "name": "Madhu", "age": "20"},
    {"roll": "104", "name": "Malini", "age": "20"},
    {"roll": "105", "name": "Prem", "age": "18"},
    {"roll": "106", "name": "Maha", "age": "20"},
    {"roll": "107", "name": "Ananth", "age": "20"},
    {"roll": "108", "name": "Mega", "age": "18"},
    {"roll": "109", "name": "Suba", "age": "20"},
    {"roll": "110", "name": "Sudha", "age": "19"},
    {"roll": "111", "name": "Srika", "age": "18"},
    {"roll": "112", "name": "Chithu", "age": "19"},
    {"roll": "113", "name": "Santhiya", "age": "20"},
    {"roll": "114", "name": "Chountharya", "age": "19"}
]

def addstudent():
    roll = input("Enter Roll No: ")

    for s in students:
        if s["roll"] == roll:
            print("Roll No Already Exists")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")

    student = {
        "roll": roll,
        "name": name,
        "age": age
    }

    students.append(student)
    print("Student Added Successfully ")

def viewstudents():
    for s in students:
        print("Roll No:", s["roll"])
        print("Name:", s["name"])
        print("Age:", s["age"])
        print("----------------")

def searchstudent():
    roll = input("Enter Roll No to Search: ")

    for s in students:
        if s["roll"] == roll:
            print("Student Found")
            print(s)
            return

    print("Student Not Found")

def updatestudent():
    roll = input("Enter Roll No to Update: ")

    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter New Name: ")
            s["age"] = input("Enter New Age: ")
            print("Student Updated Successfully!")
            return

    print("Student Not Found")

def deletestudent():
    roll = input("Enter Roll No to Delete: ")

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student Deleted Successfully!")
            return

    print("Student Not Found")

while True:
    print("\n STUDENT MANAGEMENT SYSTEM ")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        addstudent()
    elif choice == "2":
        viewstudents()
    elif choice == "3":
        searchstudent()
    elif choice == "4":
        updatestudent()
    elif choice == "5":
        deletestudent()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
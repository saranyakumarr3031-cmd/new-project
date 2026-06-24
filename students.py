students = [
    {"roll": "101", "name": "Saranya", "age": "19"},
    {"roll": "102", "name": "Pandi", "age": "19"},
    {"roll": "103", "name": "madhu", "age": "20"},
	{"roll": "104", "name": "malini", "age": "20"},
	{"roll": "105", "name": "prem", "age": "18"},
	{"roll": "106", "name": "maha", "age": "20"},
	{"roll": "107", "name": "ananth", "age": "20"},
	{"roll": "108", "name": "mega", "age": "18"},
	{"roll": "109", "name": "suba", "age": "20"},
	{"roll": "110", "name": "sudha", "age": "19"},
	{"roll": "111", "name": "srika", "age": "18"},
	{"roll": "112", "name": "chithu", "age": "19"},
    {"roll": "113", "name": "santhiya", "age": "20"},
	{"roll": "114", "name": "chountharya", "age": "19"},
	
		
]


def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")

    student = {"roll": roll, "name": name, "age": age}
    students.append(student)
    print("Student Added Successfully!")

def view_students():
    for s in students:
        print("Roll No:", s["roll"])
        print("Name:", s["name"])
        print("Age:", s["age"])
        print("----------------")

def search_student():
    roll = input("Enter Roll No to Search: ")

    for s in students:
        if s["roll"] == roll:
            print("Student Found")
            print(s)
            return

    print("Student Not Found")

def update_student():
    roll = input("Enter Roll No to Update: ")

    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter New Name: ")
            s["age"] = input("Enter New Age: ")
            print("Student Updated Successfully!")
            return

    print("Student Not Found")

def delete_student():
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
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")
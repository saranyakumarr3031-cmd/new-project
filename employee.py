class Employee:
    def __init__(self, emp_id, name, salary, department):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.department = department

    def display_details(self):
        print(f"ID: {self.emp_id}, Name: {self.name}, "
              f"Salary: {self.salary}, Department: {self.department}")

    def give_raise(self, amount):
        self.salary += amount
        print(f"{self.name}'s new salary is {self.salary}")


class EmployeeManagement:
    def __init__(self):
        self.employees = []  

    def add_employee(self, emp_id, name, salary, department):
        emp = Employee(emp_id, name, salary, department)
        self.employees.append(emp)
        print(f"Employee {name} added successfully.")

    def remove_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                self.employees.remove(emp)
                print(f"Employee with ID {emp_id} removed.")
                return
        print("Employee not found.")

    def search_employee(self, emp_id):
        for emp in self.employees:
            if emp.emp_id == emp_id:
                emp.display_details()
                return
        print("Employee not found.")

    def display_all(self):
        if not self.employees:
            print("No employees to display.")
        else:
            for emp in self.employees:
                emp.display_details()



manager = EmployeeManagement()

manager.add_employee(1, "Arun", 25000, "IT")
manager.add_employee(2, "Divya", 30000, "HR")

manager.display_all()

manager.search_employee(1)

manager.employees[0].give_raise(2000)

manager.remove_employee(2)

manager.display_all()
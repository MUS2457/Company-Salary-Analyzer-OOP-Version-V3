from company_oop import Employee, Department


def get_department():
    while True:
        department = input("Enter department: ('done' to finish and 'exit' to quit").strip()
        if department.lower() in ('done', 'exit'):
            return department.lower()
        elif any(char.isdigit() for char in department) or department == '' :
            print("Invalid department")
            continue
        else :
            return department.capitalize()

def get_employee(department):
    while True:
        employee = input(f"Enter employee from {department}: ('done' to finish )").strip()
        if employee.lower() == 'done' :
            return employee.lower()
        elif any(char.isdigit() for char in employee) or employee == '' :
            print("Invalid employee")
            continue
        else:
            return employee.capitalize()

def get_salary(department, employee):
    while True:
        try :
            salary = float(input(f"Enter salary of {employee} from {department}: "))
            if salary < 0 :
                print("salary cannot be negative")
                continue
            return salary

        except ValueError :
            print("Invalid salary")
            continue

def company_data():
    company = {}
    while True:
        department = get_department()
        if department == 'exit' :
            print("Exiting program")
            break
        elif department == 'done' :
            break
        section = Department(department)
        while True:
            employee = get_employee(department)
            if employee == "done" :
                break
            salary = get_salary(department, employee)

            section.add_employee(employee, salary)
        company[department] = section

    return company



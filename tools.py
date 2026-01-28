import data_handling

def searched_employee() :
    history = data_handling.load_departments()
    if not history:
        return None
    employee_info = {}
    while True :
        user = input("Enter employee name or 'exit' to quit : ").strip()
        if user == 'exit' :
            return None
        elif any(char.isdigit() for char in user) or user == "":
            print("Enter an existing employee name !")
            continue

        name_capital = user.capitalize()

        for timestamp, company in history.items() :
            for department,section in company.items() :
                if name_capital in section.departments :
                    employee_info[name_capital] = {"employee" : name_capital,"department": department, "salary": section.departments[name_capital]}
                    return employee_info

def top_3_salaries() :
    history = data_handling.load_departments()
    if not history:
        return {}
    employees = {}
    for timestamp, company in history.items() :
        for department,section in company.items() :
            for employee, salary in section.departments.items() :
                employees[employee] = salary
    sorted_employees = sorted(employees.items(), key=lambda x: x[1],reverse=True)[0:3]
    return sorted_employees

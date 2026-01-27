import data_handling
import company_oop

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

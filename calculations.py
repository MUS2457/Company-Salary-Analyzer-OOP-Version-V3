def total_salaries(data):

    if data :
        total_salary = 0
        number_of_employees = 0
        for department ,section in data.items():
            for employee,salary in section.departments.items():
                total_salary += salary
                number_of_employees += 1
        average_salary_company = total_salary/number_of_employees if number_of_employees > 0 else 0
        return total_salary,number_of_employees,average_salary_company
    return None,None,None

def average_salary_per_department(data):
    if not data:
        return {}
    average_department = {}
    for department,section in data.items():
        salaries = sum(section.departments.values())
        employee_count = len(section.departments)
        average_salary = salaries/employee_count if employee_count > 0 else 0
        average_department[department] = average_salary
    return average_department

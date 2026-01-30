def company_stats(data):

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

def top_low_paid_employees(data):
    if not data:
        return ()
    amount_top = float("-inf")
    amount_low = float("inf")

    top_paid_employee = ""
    lowest_paid_employee = ""
    top_paid_employee_department = ""
    lowest_paid_employee_department = ""
    for department,section in data.items():
        for employee,salary in section.departments.items():
            if salary>amount_top :
                amount_top = salary
                top_paid_employee = employee
                top_paid_employee_department = department

            if  salary < amount_low :
                amount_low = salary
                lowest_paid_employee = employee
                lowest_paid_employee_department = department

    return (top_paid_employee,top_paid_employee_department,
            lowest_paid_employee,lowest_paid_employee_department,
            amount_top,amount_low
    )

def top_low_paid_department(data):
    if not data:
        return None,None
    average_department = average_salary_per_department(data)
    top_paid_department = max(average_department, key=average_department.get)
    low_paid_department = min(average_department, key=average_department.get)
    return (top_paid_department,low_paid_department,
            average_department[top_paid_department],average_department[low_paid_department]
    )

def get_departments_above_company_average(data):
    if not data:
        return {}
    above_average = {}
    tl_salaries,tl_employees,average_company = company_stats(data)
    average_department = average_salary_per_department(data)
    for departments,averages in average_department.items():
        if averages > average_company:
            above_average[departments] = averages
    return above_average

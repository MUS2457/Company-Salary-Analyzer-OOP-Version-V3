def total_salaries(data):

    if data :
        total_salary = 0
        number_of_employees = 0
        for name ,student in data.items():
            for employee,salary in student.departments.items():
                total_salary += salary
                number_of_employees += 1
        average_salary_company = total_salary/number_of_employees if number_of_employees > 0 else 0
        return total_salary,number_of_employees,average_salary_company
    return None,None,None


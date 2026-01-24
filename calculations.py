def total_salaries(data):
    total_salary = 0
    for name ,student in data.items():
        total_salary += student.salary
        number_of_employees = len(student.employee)
        average_salary_across_company= round(total_salary / number_of_employees,1)
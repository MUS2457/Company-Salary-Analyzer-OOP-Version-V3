import calculations
import company_input
import data_handling
import tools
from calculations import company_stats


def menu ():
    print("---Company Salary Analyser---")
    print("1. Add employees and analyse.")
    print("2. Search employee.")
    print("3. Top 3 salaries.")
    print("4. Exit.")

def main():
    while True:
        menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            data = company_input.company_data()

            (total_salary,
             number_of_employees,
             average_salary_company) = calculations.company_stats(data)

            average_department = calculations.average_salary_per_department(data)

            (top_paid_employee, top_paid_employee_department,
             lowest_paid_employee, lowest_paid_employee_department,
             amount_top, amount_low ) = calculations.top_low_paid_employees(data)




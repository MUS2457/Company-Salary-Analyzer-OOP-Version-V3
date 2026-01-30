import calculations
import company_input
import data_handling
import tools


def menu():
    print("\n--- Company Salary Analyser ---")
    print("1. Add employees and analyse")
    print("2. Search employee")
    print("3. Top 3 salaries")
    print("4. Exit")


def handle_analysis():
    data = company_input.company_data()

    (
        total_salary,
        number_of_employees,
        average_salary_company
    ) = calculations.company_stats(data)

    average_department = calculations.average_salary_per_department(data)

    (
        top_paid_employee,
        top_paid_employee_department,
        lowest_paid_employee,
        lowest_paid_employee_department,
        amount_top,
        amount_low
    ) = calculations.top_low_paid_employees(data)

    (
        top_paid_department,
        low_paid_department,
        top_paid_department_average,
        low_paid_department_average
    ) = calculations.top_low_paid_department(data)

    above_average = calculations.get_departments_above_company_average(data)

    print("\n--- Results ---")
    print(f"Total Salary: {total_salary}")
    print(f"Number of Employees: {number_of_employees}")
    print(f"Average Salary (Company): {average_salary_company}")

    print("\n--- Average Salary per Department ---")
    for department, average in average_department.items():
        print(f"{department}: {average}")

    print(f"\nTop Paid Employee: {top_paid_employee} ({top_paid_employee_department})")
    print(f"Lowest Paid Employee: {lowest_paid_employee} ({lowest_paid_employee_department})")

    print(f"\nTop Paid Department: {top_paid_department} ({top_paid_department_average})")
    print(f"Lowest Paid Department: {low_paid_department} ({low_paid_department_average})")

    print("\n--- Departments Above Company Average ---")
    for department, average in above_average.items():
        print(f"{department}: {average}")

    data_handling.save_json(data)
    print("\nData saved successfully.")


def handle_search():
    searched_employee = tools.searched_employee()

    if searched_employee is None:
        print("Search cancelled.")
        return

    for employee, info in searched_employee.items():
        print(f"\nEmployee: {employee}")
        print(f"Department: {info['department']}")
        print(f"Salary: {info['salary']}")


def handle_top_salaries():
    top_salaries = tools.top_3_salaries()

    if not top_salaries:
        print("No employees found.")
        return

    print("\n--- Top 3 Salaries ---")
    for employee, salary in top_salaries:
        print(f"{employee}: {salary}")


def main():
    while True:
        menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            handle_analysis()

        elif choice == "2":
            handle_search()

        elif choice == "3":
            handle_top_salaries()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

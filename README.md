Overview

Company Salary Analyzer is a command-line Python application that allows users to input company salary data and generate useful insights using Object-Oriented Programming (OOP).

This project is a refactored and improved version of an earlier procedural implementation, redesigned to be cleaner, more maintainable, and easier to extend.

Features

Add employees with departments and salaries

Calculate total company salary

Calculate average salary per department

Calculate company-wide average salary

Identify:

Highest-paid employee

Lowest-paid employee

Highest-paying department

Lowest-paying department

List departments with above-average salaries

Search for a specific employee

Display top 3 salaries

Save data using structured storage

Project Structure
company_salary_analyzer/
│
├── main.py                  # Application entry point
├── company_input.py         # User input and data creation
├── calculations.py          # Salary calculations and statistics
├── tools.py                 # Search and helper utilities
├── data_handling.py         # Data persistence (JSON)
├── models/
│   ├── employee.py          # Employee class
│   └── department.py        # Department class
│
├── README.md
└── .gitignore

Technologies Used

Python 3

Object-Oriented Programming (OOP)

JSON for data persistence

Git & GitHub for version control

How to Run

Clone the repository:

git clone <repository-url>


Navigate to the project folder:

cd company_salary_analyzer


Run the program:

python main.py

Design Notes

The application uses OOP to avoid deeply nested dictionaries and improve clarity.

Business logic is separated from user interaction.

Defensive programming is used to handle empty data and invalid input safely.

The project follows a modular structure to make future expansion easier.

Learning Goals

This project was built to practice:

Designing clean OOP models

Refactoring procedural code into classes

Writing maintainable, readable Python code

Using Git for real-world version control workflows

Future Improvements

Add unit tests

Improve input validation

Export reports in multiple formats

Add persistence using a database

Author

Amine Mustapha

class Employee:
    def __init__(self, department):
        self.department = department
        self.departments = {}

    def add_department(self, employee,salary):
        self.departments[employee] = salary
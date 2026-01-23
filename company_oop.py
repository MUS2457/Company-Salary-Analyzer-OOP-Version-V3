class Department:
    def __init__(self, department):
        self.department = department
        self.departments = {}

    def add_employee(self, employee,salary):
        self.departments[employee] = salary
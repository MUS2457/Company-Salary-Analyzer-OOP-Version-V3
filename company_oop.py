class Employee:
    def __init__(self, name):
        self.name = name
        self.departments = {}

    def add_department(self, department,salary):
        self.departments[department] = salary
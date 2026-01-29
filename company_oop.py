class Department:
    def __init__(self, department):
        self.department = department
        self.departments = {}

    def add_employee(self, employee,salary):
        self.departments[employee] = salary

    def to_dict(self):
        return {
            'department': self.department,'employees':self.departments
        }

    @classmethod
    def from_dict(cls, dictionary):
        section = cls(dictionary['department'])
        section.departments = dictionary['employees']
        return section



from datetime import datetime
import json
from json import JSONDecodeError
from company_oop import Department

FILE = "company_salary_analyser_v3.json"


def save_json(data):
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    try:
        with open(FILE, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, JSONDecodeError):
        history = {}

    company = {}
    for department_name, department_obj in data.items():
        company[department_name] = department_obj.to_dict()

    history[timestamp] = company

    with open(FILE, "w") as file:
        json.dump(history, file, indent=4)


def load_departments():
    try:
        with open(FILE, "r") as file:
            history = json.load(file)
    except (FileNotFoundError, JSONDecodeError):
        return {}

    all_snapshots = {}

    for timestamp, departments in history.items():
        rebuilt_departments = {}

        for name, dept_data in departments.items():
            rebuilt_departments[name] = Department.from_dict(dept_data)

        all_snapshots[timestamp] = rebuilt_departments

    return all_snapshots

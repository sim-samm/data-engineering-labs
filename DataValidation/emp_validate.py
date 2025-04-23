import csv
from sys import stderr

class NameValueError(Exception):
    """Raised when name field doesn't exist"""
    def __init__(self, row_number, row):
        super().__init__(f"Row {row_number} has no name: {row}")

class SalaryValueError(Exception):
    """Raised when salary field doesn't exist"""
    def __init__(self, row_number, row):
        super().__init__(f"Row {row_number} has no salary: {row}")

with open("employees.csv", newline='') as in_file:
    dialect = csv.Sniffer().sniff(in_file.read(1024))
    in_file.seek(0)
    reader = csv.DictReader(in_file, restkey='extra', dialect=dialect)

    empty_name_count = 0
    empty_salary_count = 0
    for i, row in enumerate(reader, start=1):
        try:
            if 'name' not in row or not row['name']:
                raise NameValueError(i, row)

            if 'salary' not in row or not row['salary']:
                raise SalaryValueError(i, row)

        except NameValueError as e:
            print(f"Name Error: {e}", file=stderr)
            empty_name_count += 1
        except SalaryValueError as e:
            print(f"Salary Error: {e}", file=stderr)
            empty_salary_count += 1

print(f'Empty Name Violations: {empty_name_count}')
print(f'Empty Salary Violations: {empty_salary_count}')

import csv
from sys import stderr

class NameValueError(Exception):
    """Raised when name field doesn't exist"""
    pass

class SalaryValueError(Exception):
    """Raised when salayr field doesn't exist"""

with open("employees.csv", newline='') as in_file:
    dialect = csv.Sniffer().sniff(in_file.read(1024)) #determine csv type
    in_file.seek(0) #reset to begnning
    reader = csv.DictReader(in_file, restkey='extra', dialect=dialect)

    empty_name_count = 0
    for i, row in enumerate(reader, start=1): #enumerate to track row number
        try:
            assert 'name' in row and row['name'], f"Row {i} has no name!"
        except AssertionError as e:
            print(f"Assertion failed: {e}", file=stderr)
            empty_name_count += 1

print(f'Empty Name Violations: {empty_name_count}')

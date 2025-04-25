import csv
from assertions import *
from collections import Counter

# --- Globals --- #
FILENAME = "employees.csv"


# Read CSV file
with open(FILENAME, newline='') as file1:
    dialect = csv.Sniffer().sniff(file1.read(1024))
    file1.seek(0)

    # First pass: collect IDs
    reader1 = csv.DictReader(file1, restkey='extra', dialect=dialect)
    # employee_ids = [row['eid'] for row in reader1]
    employee_ids = Counter(row['eid'] for row in reader1)

    # Reset for actual row-by-row processing
    file1.seek(0)
    reader1 = csv.DictReader(file1, restkey='extra', dialect=dialect)
    field_names = reader1.fieldnames

    # Initialize Limits
    field_limits = {
        'hire_date': 2015,
        'salary': 0
    }

    # Initialize Intra-record Assertions
    intra_record_rules = {
        'hire_date': hire_after_birth,
        'eid': eid_not_reports_to
    }

    # Initialize Inter-record Assertions
    inter_record_rules = {
        'reports_to': manager_is_employee,
        'eid': employee_ids_unique
    }

    # Initialize Counts
    empty_field_counts = {key: 0 for key in field_names} 
    limit_violation_counts = {key: 0 for key in field_limits}
    intra_record_counts = {key: 0 for key in intra_record_rules}
    inter_record_counts = {key: 0 for key in inter_record_rules}
    

    for i, row in enumerate(reader1, start=1):
        # Existence Assertions
        # for field in empty_field_counts:
            # empty_field_counts[field] += check_empty_field(i, field, row)
# 
        # # Lower Limit Assertions
        # for field, limit in field_limits.items():
            # limit_violation_counts[field] += check_lower_limit(i, field, row, limit)
# 
        # #Intra-record Assertion
        # for field, rule in intra_record_rules.items():
            # intra_record_counts[field] += try_intra_rule(i, row, rule)

        #Inter-record Assertion
        for field, rule in inter_record_rules.items():
            inter_record_counts[field] += try_inter_rule(i, row, rule, employee_ids)

        
    #Print Results
    # print('\n---------- Empty Field Violations ---------')
    # for field in empty_field_counts:
        # print(f'Empty {field} violations: {empty_field_counts[field]}')
    # print('\n---------- Limit Field Violations ---------')
    # for field in limit_violation_counts:
        # print(f'Limit {field} violations: {limit_violation_counts[field]}')
    # print('\n---------- Intra Field Violations ---------')
    # for field in intra_record_counts:
        # print(f'Intra {field} violations: {intra_record_counts[field]}')
    print('\n---------- Inter Field Violations ---------')
    for field in inter_record_counts:
        print(f'Inter {field} violations: {inter_record_counts[field]}')



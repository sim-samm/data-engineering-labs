from datetime import datetime
from sys import stderr
from custom_errors import *


# ---------- Empty Field Assertions ---------- #
def check_empty_field(row_num, field_name, row) -> int:
    try:
        if field_name not in row or not row[field_name]:
            raise MissingValueError(row_num, field_name, row)
        return 0
    except MissingValueError as e:
        print(f"Error Missing Value: {e}", file=stderr)
        return 1


# ---------- Limit Assertions ---------- #
def check_lower_limit(row_num, field_name, row, limit) -> int:
    value = row[field_name]
    try: #Parsing as a date
        date = datetime.strptime(row[field_name], '%Y-%m-%d')
        to_compare = date.year
    except ValueError:
        try: #Then try parsing as an integer
            to_compare = int(row[field_name])
        except ValueError:
            print(f"Invalid value for {field_name} in row {row_num}: {value}", file=stderr)
            return 1
    try:
        if to_compare < limit:
            raise LowerLimitValueError(row_num, field_name, row, limit)
        return 0
    except LowerLimitValueError as e:
        print(f"Error value less than {limit}: {e}", file=stderr)
        return 1


# ---------- Intra-Record Assertions ---------- #
def hire_after_birth(row):
    rule = "'hire_date' must be after 'birth_date'."
    hire = datetime.strptime(row['hire_date'], '%Y-%m-%d')
    birth = datetime.strptime(row['birth_date'], '%Y-%m-%d')
    if hire < birth:
        return rule


def eid_not_reports_to(row):
    rule = "'eid' and 'reports_to' must be different"
    if row['eid'] == row['reports_to']:
        return rule


def try_intra_rule(row_num, row, rule) -> int:
    try:
        message = rule(row)
        if message is not None:
            raise IntraRecordError(row_num, row, message)
        return 0
    except IntraRecordError as e:
        print(f'{e}', file=stderr)
        return 1


# ---------- Inter-Record Assertions ---------- #
def manager_is_employee(row, employee_ids):
    rule = "'reports_to' value must appear in 'eid' column"
    return rule if row['reports_to'] not in employee_ids else None

def employee_ids_unique(row, employee_ids):
    rule = "'eid' value must be unique"
    employee_id = row['eid']
    return rule if employee_ids[employee_id] != 1 else None


def try_inter_rule(row_num, row, rule, field_set) -> int:
    try:
        message = rule(row, field_set)
        if message is not None:
            raise InterRecordError(row_num, row, message)
        return 0
    except InterRecordError as e:
        print(f'{e}', file=stderr)
        return 1


# ---------- Inter-Record Assertions ---------- #
def city_multi_employee(row):
    rule "each 'city' must have more than one 'eid'"
    


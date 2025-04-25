class MissingValueError(Exception):
    """Raised when field doesn't exist"""
    def __init__(self, row_number, field_name, row):
        super().__init__(f"Row {row_number} has no {field_name}: {row}")

class LowerLimitValueError(Exception):
    """Raised when field below limit"""
    def __init__(self, row_number, field_name, row, limit):
        super().__init__(f"Row {row_number} has {field_name} less than {limit}: {row}")

class IntraRecordError(Exception):
    """Raised when a field constraint fails"""
    def __init__(self, row_number, row, message):
        super().__init__(f"Row {row_number} violated rule: {message}: {row}")

class InterRecordError(Exception):
    """Raised when a mult-field relationship fails"""
    def __init__(self, row_number, row, message):
        super().__init__(f"Row {row_number} violated rule: {message}: {row}")

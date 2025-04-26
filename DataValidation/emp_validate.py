import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

employee_frame = pd.read_csv("employees.csv")

#Convert to dates
employee_frame['hire_date'] = pd.to_datetime(employee_frame['hire_date'], errors='coerce')
employee_frame['birth_date'] = pd.to_datetime(employee_frame['birth_date'], errors='coerce')

# Step 2 - Existence
empty_name_count = employee_frame['name'].isnull().sum()
empty_salary_count = employee_frame['salary'].isnull().sum()

# Step 3 - Limits
early_hire_count = (employee_frame['hire_date'].dt.year < 2015).sum()
negative_eid_count = (employee_frame['eid'] < 0).sum()

# Step 4 - Intra (within a row)
invalid_birth_hire_count = (employee_frame['birth_date'] > employee_frame['hire_date']).sum()
invalid_eid_reporto_count = (employee_frame['eid'] == employee_frame['reports_to']).sum()

# Step 5 - Inter (within a column)
invalid_manager_mask = ~employee_frame['reports_to'].isin(employee_frame['eid']) # negate element-wise check
invalid_manager_count = invalid_manager_mask.sum() 
repeated_eid_count = employee_frame['eid'].duplicated().sum()

# Step 6 - Summaries
city_counts = employee_frame['city'].value_counts()
single_emp_city_count = (city_counts == 1).sum()
not_two_names_count = (employee_frame['name'].str.split().str.len() != 2).sum() #acces string attribute twice for split and length

# Step 7 - Statistical
employee_frame['salary'] = pd.to_numeric(employee_frame['salary'], errors='coerce')
salary_clean = employee_frame['salary'].dropna()
# print(salary_clean.describe())
# sns.histplot(salary_clean, kde=True, log_scale=(True, False))
# plt.title("Salary Distribution")
# plt.xlabel("Salary (log scale)")
# plt.ylabel("Frequency")
# plt.show()

title_lengths = employee_frame['name'].str.len() 
print(title_lengths.describe())
sns.histplot(title_lengths, kde=True)
plt.title("Title Length Distribution")
plt.xlabel("Title Length")
plt.ylabel("Frequency")
plt.show()


# Prints
# print(f'Empty names: {empty_name_count}')
# print(f'Empty salaries: {empty_salary_count}')
# print(f'Early hires: {early_hire_count}')
# print(f'Negative employee ids: {negative_eid_count}')
# print(f'Invalid birth-hire dates: {invalid_birth_hire_count}')
# print(f'Invalid eid-reports_to dates: {invalid_eid_reporto_count}')
# print(f'Invalid managers: {invalid_manager_count}')
# print(f'Duplicate eids: {repeated_eid_count}')
# print(f'Single employee cities: {single_emp_city_count}')
# print(f'More than two names: {not_two_names_count}')

# Employee details program using sys.argv (Jenkins compatible)

import sys

emp_name = sys.argv[1]
emp_id = sys.argv[2]
department = sys.argv[3]
salary = float(sys.argv[4])

print("\nEmployee Details")
print("Name:", emp_name)
print("Employee ID:", emp_id)
print("Department:", department)
print("Salary:", salary)

if salary >= 50000:
    print("Status: Eligible for bonus")
else:
    print("Status: Not eligible for bonus")

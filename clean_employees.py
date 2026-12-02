
import csv

input_file = "data/employees.csv"
output_file = "data/cleaned_employees.csv"

valid_employees = []
invalid_count = 0

with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for employee in reader:
        if (
            employee["id"]
            and employee["name"]
            and employee["department"]
            and employee["salary"]
        ):
            valid_employees.append(employee)
        else:
            invalid_count += 1

with open(output_file, "w", newline="") as file:
    fieldnames = ["id", "name", "department", "salary"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(valid_employees)

print("Employee Data Cleaning Completed!")
print("Total employees:", len(valid_employees) + invalid_count)
print("Valid employees:", len(valid_employees))
print("Invalid employees:", invalid_count)
print("Cleaned data saved to:", output_file)

# Department Summary
department_count = {}

for employee in valid_employees:
    department = employee["department"]

    if department in department_count:
        department_count[department] += 1
    else:
        department_count[department] = 1

print("\nDepartment Summary:")

for department, count in department_count.items():
    print(f"{department}: {count} employees")


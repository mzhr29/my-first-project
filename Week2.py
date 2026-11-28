# Software Bug Tracking System
# This program takes bug details from the user, calculates the cost and time,
# and prints a bug report.

# ----- Step 1: Get input from the user -----
project_name = input("Enter project name: ")
bug_id = input("Enter bug ID: ")
description = input("Enter bug description: ")
severity = int(input("Enter bug severity (1-5): "))
fix_hours = float(input("Enter estimated hours to fix the bug: "))
hourly_rate = float(input("Enter developer hourly rate ($): "))
reproducible_input = input("Is the bug reproducible? (yes/no): ")

# Change the yes/no answer into True/False so we can use it in checks later
if reproducible_input.lower() == "yes":
    reproducible = True
else:
    reproducible = False

# ----- Step 2: Calculations -----
fixing_cost = fix_hours * hourly_rate      # cost of fixing only
testing_hours = fix_hours * 0.25           # testing time is 25% of fixing hours
total_hours = fix_hours + testing_hours    # fixing + testing time
total_cost = total_hours * hourly_rate     # total cost including testing

# ----- Step 3: Checks using comparison operators -----
is_critical = severity >= 4                # critical if severity is 4 or 5
long_fix = fix_hours > 8                   # fix takes more than 8 hours
over_budget = total_cost > 1000            # total cost is more than $1,000
urgent = is_critical and reproducible      # urgent only if both are true

# ----- Step 4: Print the bug report -----
print()
print("========== BUG REPORT ==========")
print(f"Project: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Description: {description}")
print(f"Severity: {severity}")
print(f"Reproducible: {reproducible_input}")
print()
print(f"Fixing hours: {fix_hours}")
print(f"Fixing cost: ${fixing_cost:.2f}")
print(f"Testing hours: {testing_hours}")
print(f"Total time (with testing): {total_hours} hours")
print(f"Total cost (with testing): ${total_cost:.2f}")
print()
print(f"Critical bug (severity >= 4): {is_critical}")
print(f"Fix takes more than 8 hours: {long_fix}")
print(f"Total cost over $1,000: {over_budget}")
print(f"Needs urgent attention: {urgent}")
print("================================")
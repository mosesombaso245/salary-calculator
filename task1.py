print("=" * 50)
print("KLM COMPANY - AI SALARY CALCULATOR")
print("=" * 50)

# Input employee details
payroll_number = input("Enter Payroll Number: ")
name = input("Enter Employee Name: ")
gender = input("Enter Gender (M/F): ")
job_group = input("Enter Job Group (J/K/L/M): ").upper()
basic_salary = float(input("Enter Basic Salary (KES): "))

# Determine house allowance based on job group
allowances = {
    'J': 5000,
    'K': 5500,
    'L': 6000,
    'M': 6500
}

# Get house allowance
house_allowance = allowances.get(job_group, 0)

# Compute salary components
gross_pay = basic_salary + house_allowance
taxes = 0.12 * basic_salary  # 12% of salary
net_pay = gross_pay - taxes

# Display results
print("\n" + "=" * 50)
print("EMPLOYEE PAYROLL DETAILS")
print("=" * 50)
print(f"Payroll Number: {payroll_number}")
print(f"Name: {name}")
print(f"Gender: {gender}")
print(f"Job Group: {job_group}")
print(f"\nBasic Salary: KES {basic_salary:,.2f}")
print(f"House Allowance: KES {house_allowance:,.2f}")
print(f"Gross Pay: KES {gross_pay:,.2f}")
print(f"Taxes (12%): KES {taxes:,.2f}")
print(f"Net Pay: KES {net_pay:,.2f}")
print("=" * 50)
print("AI Insight: Net pay calculated successfully!")
print("=" * 50)
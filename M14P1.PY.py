#define the object

class Employee:

    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary
        self.email_address = first_name + "." + last_name + "@company.com"

    def bonus(self, bonus_rate):
        bonus_amount = float(bonus_rate) * float(self.salary)
        return bonus_amount


#main - execution begins here

#instantiate the object

employee1 = Employee("Carlos", "Ramirez", 75000.00)


#use the object

print("Employee Bonus")
print("Employee:", employee1.first_name, employee1.last_name)
print(f"Salary: ${employee1.salary:,.2f}")

bonus_rate = float(input("Enter bonus rate as a decimal (0.10 for 10%): "))

bonus_amount = employee1.bonus(bonus_rate)

print(f"Employee bonus: ${bonus_amount:,.2f}")
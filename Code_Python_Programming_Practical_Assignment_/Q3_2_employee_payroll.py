# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 3
# Question Number: 3.2

"""
University Employee & Payroll System

OOP concepts:
- Abstract class
- Inheritance
- Polymorphism
- Encapsulation
- Operator overloading
"""

from abc import ABC, abstractmethod


class PayrollError(Exception):
    """Raised for invalid employee data."""


# Base Class
class Employee(ABC):
    employee_count = 0

    DA_PERCENT = 0.20
    HRA_PERCENT = 0.15
    PF_PERCENT = 0.12

    def __init__(self, emp_id, name, department, basic_pay):
        if not name.strip():
            raise PayrollError("Name cannot be empty")

        self.emp_id = emp_id
        self.name = name.strip()
        self.department = department.strip()
        self.basic_pay = basic_pay

        Employee.employee_count += 1

    @property
    def basic_pay(self):
        return self.__basic_pay

    @basic_pay.setter
    def basic_pay(self, value):
        if value <= 0:
            raise PayrollError("Basic pay must be greater than zero")

        self.__basic_pay = float(value)

    @abstractmethod
    def role(self):
        pass

    @abstractmethod
    def extra_allowance(self):
        pass

    def gross_salary(self):
        da = self.basic_pay * self.DA_PERCENT
        hra = self.basic_pay * self.HRA_PERCENT

        return self.basic_pay + da + hra + self.extra_allowance()

    def tax(self):
        yearly = self.gross_salary() * 12

        if yearly <= 300000:
            rate = 0.0
        elif yearly <= 700000:
            rate = 0.05
        elif yearly <= 1200000:
            rate = 0.10
        else:
            rate = 0.20

        return self.gross_salary() * rate

    def provident_fund(self):
        return self.basic_pay * self.PF_PERCENT

    def net_salary(self):
        return (
            self.gross_salary()
            - self.tax()
            - self.provident_fund()
        )

    def payslip(self):
        print("\n" + "=" * 42)
        print("         UNIVERSITY PAYSLIP")
        print("=" * 42)

        print(f"ID          : {self.emp_id}")
        print(f"Name        : {self.name}")
        print(f"Role        : {self.role()}")
        print(f"Department  : {self.department}")

        print("-" * 42)

        print(f"Basic Pay      : Rs.{self.basic_pay:>10.2f}")
        print(
            f"DA (20%)       : Rs.{self.basic_pay * self.DA_PERCENT:>10.2f}"
        )
        print(
            f"HRA (15%)      : Rs.{self.basic_pay * self.HRA_PERCENT:>10.2f}"
        )
        print(
            f"Role Allowance : Rs.{self.extra_allowance():>10.2f}"
        )
        print(f"Gross Salary   : Rs.{self.gross_salary():>10.2f}")
        print(f"Tax            : Rs.{self.tax():>10.2f}")
        print(f"Provident Fund : Rs.{self.provident_fund():>10.2f}")

        print("-" * 42)
        print(f"NET SALARY     : Rs.{self.net_salary():>10.2f}")
        print("=" * 42)

    def __lt__(self, other):
        return self.net_salary() < other.net_salary()

    def __str__(self):
        return (
            f"{self.emp_id:<7}{self.name:<18}{self.role():<22}"
            f"{self.department:<10}Rs.{self.net_salary():>10.2f}"
        )


# Child Classes
class Professor(Employee):
    def __init__(self, emp_id, name, department, basic_pay, research_papers=0):
        super().__init__(emp_id, name, department, basic_pay)
        self.research_papers = research_papers

    def role(self):
        return "Professor"

    def extra_allowance(self):
        return 5000 + 1000 * self.research_papers


class AssociateProfessor(Employee):
    def __init__(self, emp_id, name, department, basic_pay, research_papers=0):
        super().__init__(emp_id, name, department, basic_pay)
        self.research_papers = research_papers

    def role(self):
        return "Associate Professor"

    def extra_allowance(self):
        return 3000 + 500 * self.research_papers


class Lecturer(Employee):
    def __init__(self, emp_id, name, department, basic_pay, extra_hours=0):
        super().__init__(emp_id, name, department, basic_pay)
        self.extra_hours = extra_hours

    def role(self):
        return "Lecturer"

    def extra_allowance(self):
        return 1500 + 400 * self.extra_hours


class AdminStaff(Employee):
    def __init__(self, emp_id, name, department, basic_pay, overtime_hours=0):
        super().__init__(emp_id, name, department, basic_pay)
        self.overtime_hours = overtime_hours

    def role(self):
        return "Administrative Staff"

    def extra_allowance(self):
        return 1000 + 250 * self.overtime_hours


class VisitingFaculty(Employee):
    def __init__(self, emp_id, name, department, basic_pay, lectures=0):
        super().__init__(emp_id, name, department, basic_pay)
        self.lectures = lectures

    def role(self):
        return "Visiting Faculty"

    def extra_allowance(self):
        return 800 * self.lectures


# University Class
class University:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add(self, employee):
        if any(e.emp_id == employee.emp_id for e in self.employees):
            raise PayrollError(
                f"Employee ID {employee.emp_id} already exists"
            )

        self.employees.append(employee)

    def find(self, emp_id):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                return employee

        raise PayrollError(f"Employee {emp_id} not found")

    def show_all(self):
        if not self.employees:
            print("No employees yet.")
            return

        print(
            f"\n{'ID':<7}{'Name':<18}{'Role':<22}"
            f"{'Dept':<10}{'Net Salary':>14}"
        )

        print("-" * 71)

        for employee in sorted(self.employees, key=lambda e: e.emp_id):
            print(employee)

    def payroll_summary(self):
        if not self.employees:
            print("No employees yet.")
            return

        total_gross = sum(e.gross_salary() for e in self.employees)
        total_net = sum(e.net_salary() for e in self.employees)
        total_tax = sum(e.tax() for e in self.employees)

        top = max(self.employees)
        low = min(self.employees)

        print("\n----- PAYROLL SUMMARY -----")
        print(f"Employees        : {len(self.employees)}")
        print(f"Total gross      : Rs.{total_gross:.2f}")
        print(f"Total tax        : Rs.{total_tax:.2f}")
        print(f"Total net payout : Rs.{total_net:.2f}")
        print(
            f"Highest paid     : {top.name} "
            f"(Rs.{top.net_salary():.2f})"
        )
        print(
            f"Lowest paid      : {low.name} "
            f"(Rs.{low.net_salary():.2f})"
        )

        departments = {}

        for employee in self.employees:
            departments[employee.department] = (
                departments.get(employee.department, 0)
                + employee.net_salary()
            )

        print("Department-wise net payout:")

        for dept, amount in sorted(departments.items()):
            print(f"   {dept:<10} Rs.{amount:.2f}")


# Input Helper
def read_number(message, cast=float, minimum=0):
    while True:
        try:
            value = cast(input(message))

            if value < minimum:
                print(f"Value must be at least {minimum}.")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a number.")


# Add Employee Menu
def add_employee_menu(university):
    print(
        "\nSelect role: 1.Professor 2.Associate Professor "
        "3.Lecturer 4.Admin Staff 5.Visiting Faculty"
    )

    role = input("Role: ").strip()

    if role not in {"1", "2", "3", "4", "5"}:
        print("Invalid role.")
        return

    emp_id = input("Employee ID: ").strip().upper()
    name = input("Name: ").strip()
    department = input("Department: ").strip()

    basic = read_number("Basic pay (Rs.): ", float, 1)

    if role == "1":
        papers = read_number("Number of research papers: ", int)
        employee = Professor(emp_id, name, department, basic, papers)

    elif role == "2":
        papers = read_number("Number of research papers: ", int)
        employee = AssociateProfessor(
            emp_id, name, department, basic, papers
        )

    elif role == "3":
        hours = read_number("Extra teaching hours per month: ", int)
        employee = Lecturer(emp_id, name, department, basic, hours)

    elif role == "4":
        hours = read_number("Overtime hours per month: ", int)
        employee = AdminStaff(emp_id, name, department, basic, hours)

    else:
        lectures = read_number("Lectures delivered this month: ", int)
        employee = VisitingFaculty(
            emp_id, name, department, basic, lectures
        )

    university.add(employee)

    print(
        f"{employee.role()} {employee.name} added successfully."
    )


# Main Function
def main():
    university = University("Python Institute of Technology")

    # Demo Data
    university.add(
        Professor("P101", "Dr. Anil Mehta", "CSE", 90000, 12)
    )
    university.add(
        AssociateProfessor("A201", "Dr. Kavita Rao", "AIML", 70000, 6)
    )
    university.add(
        Lecturer("L301", "Rahul Singh", "ECE", 45000, 10)
    )
    university.add(
        AdminStaff("S401", "Sunita Devi", "Admin", 30000, 8)
    )
    university.add(
        VisitingFaculty("V501", "Prof. Neha Jain", "AIML", 20000, 15)
    )

    print("=" * 50)
    print(f" {university.name.upper()}")
    print(" EMPLOYEE & PAYROLL SYSTEM")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    while True:
        print("\n===== MENU =====")
        print("1. Add employee          2. Show all employees")
        print("3. Generate payslip      4. Payroll summary")
        print("5. Give salary hike      0. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_employee_menu(university)

            elif choice == "2":
                university.show_all()

            elif choice == "3":
                emp_id = input("Employee ID: ").strip().upper()
                university.find(emp_id).payslip()

            elif choice == "4":
                university.payroll_summary()

            elif choice == "5":
                emp_id = input("Employee ID: ").strip().upper()
                employee = university.find(emp_id)

                percent = read_number("Hike percentage: ", float, 0)

                employee.basic_pay = (
                    employee.basic_pay * (1 + percent / 100)
                )

                print(
                    f"New basic pay of {employee.name}: "
                    f"Rs.{employee.basic_pay:.2f}"
                )

            elif choice == "0":
                print("Thank you! Goodbye.")
                break

            else:
                print("Invalid choice! Try again.")

        except PayrollError as error:
            print("Payroll error:", error)


if __name__ == "__main__":
    main()
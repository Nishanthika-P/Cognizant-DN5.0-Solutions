# ============================================================
# MODULE 2 - PYTHON EXERCISES: ANSWERS:
# ============================================================

# ─────────────────────────────────────────────
# Q1. Hello World
# ─────────────────────────────────────────────
print("Hello World!")

# OUTPUT IMAGE ATTACHED


# ─────────────────────────────────────────────
# Q4. Float Precision – Net Salary After Tax
# ─────────────────────────────────────────────
def calculate_net_salary(salary, tax_rate):
    if salary <= 0:
        raise ValueError("Salary must be positive.")
    if not (0 < tax_rate < 1):
        raise ValueError("Tax rate must be between 0 and 1.")
    tax = salary * tax_rate
    net = salary - tax
    return net

salary = 75000.5
tax_rate = 0.18
net = calculate_net_salary(salary, tax_rate)
print(f"Net Salary: ₹{net:.2f}")


# ─────────────────────────────────────────────
# Q5. Multiple Assignment – Coordinates
# ─────────────────────────────────────────────
def display_coordinates(coords):
    if len(coords) != 2:
        raise ValueError("Provide exactly (x, y).")
    x, y = coords
    print(f"X = {x}, Y = {y}")

display_coordinates((10, 25))


# ─────────────────────────────────────────────
# Q6. Modulo Operator – Even or Odd
# ─────────────────────────────────────────────
def check_even_odd(number):
    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")
    remainder = number % 2
    result = "Even" if remainder == 0 else "Odd"
    print(f"{number} is {result}")

number = 17
check_even_odd(number)


# ─────────────────────────────────────────────
# Q7. Floor Division – Split Bill
# ─────────────────────────────────────────────
def split_bill(total_bill, people):
    if total_bill <= 0 or people <= 0:
        raise ValueError("Bill and people count must be positive.")
    share = total_bill // people
    print(f"Each person pays: ₹{share}")

total_bill = 1250
people = 4
split_bill(total_bill, people)


# ─────────────────────────────────────────────
# Q8. Min/Max – Highest & Lowest Salary
# ─────────────────────────────────────────────
def find_min_max_salary(salaries):
    if not salaries:
        raise ValueError("Salary list cannot be empty.")
    print(f"Highest Salary: ₹{max(salaries)}")
    print(f"Lowest Salary:  ₹{min(salaries)}")

find_min_max_salary([50000, 75000, 62000, 95000])


# ─────────────────────────────────────────────
# Q9. Basic Input – Greet User
# ─────────────────────────────────────────────
def greet_user():
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    print(f"Hello, {name}! Welcome.")

greet_user()  


# ─────────────────────────────────────────────
# Q10. Numeric Input – Next Year's Age
# ─────────────────────────────────────────────
def get_next_age():
    raw = input("Enter your age: ").strip()
    if not raw.isdigit():
        print("Please enter a valid numeric age.")
        return
    age = int(raw)
    print(f"Next year you'll be {age + 1}")

get_next_age() 


# ─────────────────────────────────────────────
# Q11. Float Input – Kg to Pounds
# ─────────────────────────────────────────────
def convert_kg_to_lbs():
    raw = input("Enter weight in kg: ").strip()
    try:
        kg = float(raw)
    except ValueError:
        print("Please enter a valid decimal number.")
        return
    if kg <= 0:
        print("Weight must be positive.")
        return
    lbs = kg * 2.20462
    print(f"{kg} kg = {lbs:.2f} lbs")

convert_kg_to_lbs()  


# ─────────────────────────────────────────────
# Q12. Simple If – Pass or Fail
# ─────────────────────────────────────────────
def check_pass_fail(marks):
    if not (0 <= marks <= 100):
        raise ValueError("Marks must be between 0 and 100.")
    if marks >= 50:
        print("Result: Pass")
    else:
        print("Result: Fail")

marks = 75
check_pass_fail(marks)


# ─────────────────────────────────────────────
# Q13. If-Else – Even or Odd
# ─────────────────────────────────────────────
def even_or_odd(num):
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")

num = 8
even_or_odd(num)


# ─────────────────────────────────────────────
# Q14. If-Elif-Else – Grade Assignment
# ─────────────────────────────────────────────
def assign_grade(score):
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"Score: {score} → Grade: {grade}")

score = 88
assign_grade(score)


# ─────────────────────────────────────────────
# Q15. Nested If – Username & Password
# ─────────────────────────────────────────────
def login(username, password):
    if not username or not password:
        print("Username and password cannot be blank.")
        return
    if username == "admin":
        if password == "pass123":
            print("Login successful!")
        else:
            print("Incorrect password.")
    else:
        print("Unknown user.")

login("admin", "pass123")


# ─────────────────────────────────────────────
# Q16. For Loop – Print 1 to 5
# ─────────────────────────────────────────────
def print_numbers(count):
    if count <= 0:
        raise ValueError("Count must be positive.")
    for i in range(count):
        print(i + 1)

print_numbers(5)


# ─────────────────────────────────────────────
# Q17. While Loop – Countdown
# ─────────────────────────────────────────────
def countdown(count):
    if count <= 0:
        raise ValueError("Count must be a positive integer.")
    while count > 0:
        print(count)
        count -= 1

countdown(5)


# ─────────────────────────────────────────────
# Q18. Break Statement – First Even Number
# ─────────────────────────────────────────────
def find_first_even(range_size):
    if range_size <= 0:
        raise ValueError("Range size must be positive.")
    for i in range(range_size):
        if i % 2 == 0:
            print(f"First even number: {i}")
            break

find_first_even(10)


# ─────────────────────────────────────────────
# Q19. Continue Statement – Sum of Odd Numbers
# ─────────────────────────────────────────────
def sum_odd_numbers(limit):
    if limit <= 0:
        raise ValueError("Limit must be positive.")
    total = 0
    for i in range(limit):
        if i % 2 == 0:
            continue
        total += i
    print(f"Sum of odd numbers (0–{limit-1}): {total}")

sum_odd_numbers(10)


# ─────────────────────────────────────────────
# Q20. Pass Statement – Placeholder Function
# ─────────────────────────────────────────────
def placeholder_function():
    pass  # To be implemented later

placeholder_function()
print("Function defined")


# ─────────────────────────────────────────────
# Q21. Consistent Indentation – Nested If
# ─────────────────────────────────────────────
def check_nested(a, b):
    if a:
        if b:
            print("Nested")
    print("Function executed")

check_nested(True, True)


# ─────────────────────────────────────────────
# Q22. Comment Usage – Total Salary
# ─────────────────────────────────────────────
def calculate_total_salary():
    # Base monthly salary
    base = 50000
    # Performance bonus
    bonus = 10000
    # Total salary = base + bonus
    total = base + bonus
    print(f"Total Salary: ₹{total}")

calculate_total_salary()


# ─────────────────────────────────────────────
# Q23. Import Standard Module – Circle Area
# ─────────────────────────────────────────────
import math

def circle_area(radius):
    if radius <= 0:
        raise ValueError("Radius must be positive.")
    area = math.pi * radius ** 2
    print(f"Area of circle (r={radius}): {area:.2f}")

circle_area(7)


# ─────────────────────────────────────────────
# Q24. All Import – from math import *
# ─────────────────────────────────────────────
from math import *

def demonstrate_math():
    value = 16
    if value < 0:
        raise ValueError("Value must be non-negative.")
    print(f"sqrt({value})  = {sqrt(value):.2f}")
    print(f"pow(2, 8)      = {pow(2, 8):.0f}")
    print(f"pi             = {pi:.5f}")

demonstrate_math()


# ─────────────────────────────────────────────
# Q25. Parameters – Add Two Numbers
# ─────────────────────────────────────────────
def add(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Both inputs must be numbers.")
    return a + b

print(f"5 + 3 = {add(5, 3)}")


# ─────────────────────────────────────────────
# Q26. Multiple Parameters – Rectangle Area
# ─────────────────────────────────────────────
def area(length, width):
    if length <= 0 or width <= 0:
        raise ValueError("Length and width must be positive.")
    return length * width

print(f"Area(5, 3) = {area(5, 3)}")


# ─────────────────────────────────────────────
# Q27. Len Function – String Length
# ─────────────────────────────────────────────
def string_length(text):
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    print(f"Length of '{text}': {len(text)}")

string_length("Hello, Python!")


# ─────────────────────────────────────────────
# Q28. Write to File
# ─────────────────────────────────────────────
def write_greeting(filename="greeting.txt"):
    with open(filename, "w") as f:
        f.write("Hello World")
    print(f"Message written to {filename}")

write_greeting()


# ─────────────────────────────────────────────
# Q29. Read from File
# ─────────────────────────────────────────────
def read_file(filename="greeting.txt"):
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(f"File contents:\n{content}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

read_file()


# ─────────────────────────────────────────────
# Q30. Basic Try-Except – Safe Division
# ─────────────────────────────────────────────
def safe_divide(a, b):
    try:
        result = a / b
        print(f"{a} / {b} = {result:.2f}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

safe_divide(10, 2)
safe_divide(10, 0)


# ─────────────────────────────────────────────
# Q31. Create List – Shopping Cart
# ─────────────────────────────────────────────
def display_cart(items):
    if not items:
        raise ValueError("Cart cannot be empty.")
    print("Shopping Cart:", items)

display_cart([100, 250, 75])


# ─────────────────────────────────────────────
# Q32. Append to List – Add Expense
# ─────────────────────────────────────────────
def add_expense(expenses, amount):
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("Expense must be a positive number.")
    expenses.append(amount)
    print("Updated expenses:", expenses)

expenses = [500, 1200, 300]
add_expense(expenses, 750)


# ─────────────────────────────────────────────
# Q33. Update Dictionary – Merge Employee Details
# ─────────────────────────────────────────────
def merge_employee_data(emp1, emp2):
    if not isinstance(emp1, dict) or not isinstance(emp2, dict):
        raise TypeError("Both inputs must be dictionaries.")
    emp1.update(emp2)
    print("Updated employee data:", emp1)

emp_basic = {"name": "Arjun", "dept": "IT"}
emp_extra = {"salary": 72000, "city": "Chennai"}
merge_employee_data(emp_basic, emp_extra)


# ─────────────────────────────────────────────
# Q34. Nested Dictionary – Employee Salary Lookup
# ─────────────────────────────────────────────
company = {
    "IT": {
        "Arjun": {"salary": 72000},
        "Priya": {"salary": 68000},
    },
    "HR": {
        "Ravi": {"salary": 55000},
    }
}

def get_salary(dept, emp_name):
    if dept not in company:
        print(f"Department '{dept}' not found.")
        return
    if emp_name not in company[dept]:
        print(f"Employee '{emp_name}' not found in {dept}.")
        return
    salary = company[dept][emp_name]["salary"]
    print(f"{emp_name}'s salary ({dept}): ₹{salary}")

get_salary("IT", "Priya")


# ─────────────────────────────────────────────
# Q35. Create Tuple – Fixed Coordinates
# ─────────────────────────────────────────────
def display_fixed_coords(coords):
    if len(coords) != 2:
        raise ValueError("Coordinates must be a (x, y) tuple.")
    x, y = coords
    print(f"Coordinates → X: {x}, Y: {y}")

location = (13.0827, 80.2707)   # Chennai
display_fixed_coords(location)


# ─────────────────────────────────────────────
# Q36. Set Intersection – Common Skills
# ─────────────────────────────────────────────
def common_skills(skills_a, skills_b):
    if not isinstance(skills_a, set) or not isinstance(skills_b, set):
        raise TypeError("Inputs must be sets.")
    common = skills_a & skills_b
    print("Common skills:", common)

dev_skills   = {"Python", "SQL", "Git", "Docker"}
analyst_skills = {"SQL", "Excel", "Python", "Tableau"}
common_skills(dev_skills, analyst_skills)


# ─────────────────────────────────────────────
# Q37. Multiple Instances – Employee Roster
# ─────────────────────────────────────────────
class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print(f"Employee: {self.name} | Dept: {self.department}")

emp1 = Employee("Anjali", "Finance")
emp2 = Employee("Kiran", "Engineering")
emp3 = Employee("Meera", "Marketing")

for emp in [emp1, emp2, emp3]:
    emp.display()


# ─────────────────────────────────────────────
# Q38. Method Chaining – Set & Raise Salary
# ─────────────────────────────────────────────
class StaffMember:
    def __init__(self, name):
        self.name = name
        self.salary = 0

    def set_salary(self, amount):
        if amount <= 0:
            raise ValueError("Salary must be positive.")
        self.salary = amount
        return self

    def apply_raise(self, percent):
        if percent <= 0:
            raise ValueError("Raise percent must be positive.")
        self.salary += self.salary * (percent / 100)
        return self

    def display(self):
        print(f"{self.name}'s final salary: ₹{self.salary:,.2f}")
        return self

StaffMember("Rahul").set_salary(60000).apply_raise(15).display()


# ─────────────────────────────────────────────
# Q39. Polymorphism – Method Overriding
# ─────────────────────────────────────────────
class Worker:
    def __init__(self, name):
        self.name = name

    def work(self):
        print(f"{self.name} is working.")

class Developer(Worker):
    def work(self):
        print(f"{self.name} is writing code.")

class Designer(Worker):
    def work(self):
        print(f"{self.name} is creating designs.")

class Manager(Worker):
    def work(self):
        print(f"{self.name} is managing the team.")

team = [Developer("Saba"), Designer("Leena"), Manager("Rajan")]
for member in team:
    member.work()


# ─────────────────────────────────────────────
# Q40. Class Methods – Factory from String
# ─────────────────────────────────────────────
class EmployeeRecord:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, data_str):
        parts = data_str.split(",")
        if len(parts) != 2:
            raise ValueError("Format must be 'Name,Salary'")
        name = parts[0].strip()
        salary = int(parts[1].strip())
        return cls(name, salary)

    def __str__(self):
        return f"Name: {self.name} | Salary: ₹{self.salary}"

emp = EmployeeRecord.from_string("Shubh,75000")
print(emp)


# ─────────────────────────────────────────────
# Q41. Employee Management System (JSON I/O)
# ─────────────────────────────────────────────
import json
import os

class EmpRecord:
    def __init__(self, emp_id, name, dept, salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary

    def __str__(self):
        return f"[{self.emp_id}] {self.name} | {self.dept} | ₹{self.salary}"

    def to_dict(self):
        return {"id": self.emp_id, "name": self.name,
                "dept": self.dept, "salary": self.salary}

def save_employees(employees, path="emps.json"):
    with open(path, "w") as f:
        json.dump([e.to_dict() for e in employees], f, indent=2)
    print(f"Saved {len(employees)} employees to {path}")

def load_employees(path="emps.json"):
    if not os.path.exists(path):
        print("File not found.")
        return []
    with open(path, "r") as f:
        data = json.load(f)
    return [EmpRecord(d["id"], d["name"], d["dept"], d["salary"]) for d in data]

employees = [
    EmpRecord(1, "Anita", "IT", 80000),
    EmpRecord(2, "Vijay", "HR", 55000),
]
save_employees(employees)
loaded = load_employees()
for e in loaded:
    print(e)


# ─────────────────────────────────────────────
# Q42. Data Analysis Pipeline
# ─────────────────────────────────────────────
import statistics

def analyze_sales(filename="sales.txt"):
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
        values = []
        for line in lines:
            try:
                values.append(float(line.strip()))
            except ValueError:
                print(f"Skipping invalid entry: {line.strip()}")
        if not values:
            print("No valid data found.")
            return
        print(f"Mean:   {statistics.mean(values):.2f}")
        print(f"Median: {statistics.median(values):.2f}")
        print(f"Count:  {len(values)}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

# Create sample sales.txt and analyze
with open("sales.txt", "w") as f:
    f.write("1200\n3400\n2100\n4500\n2800\n")
analyze_sales()


# ─────────────────────────────────────────────
# Q43. Configuration Manager (configparser)
# ─────────────────────────────────────────────
import configparser

class Config:
    def __init__(self, filepath):
        self.filepath = filepath
        self.config = configparser.ConfigParser()
        self.config.read(filepath)

    def get(self, section, key):
        return self.config.get(section, key)

class DatabaseConfig(Config):
    REQUIRED_KEYS = ["host", "port", "name", "user"]

    def validate(self):
        for key in self.REQUIRED_KEYS:
            if not self.config.has_option("database", key):
                raise KeyError(f"Missing required key: {key}")
        print("Database config is valid.")

    def display(self):
        section = "database"
        for key in self.REQUIRED_KEYS:
            print(f"  {key}: {self.get(section, key)}")

# Create sample db.ini
with open("db.ini", "w") as f:
    f.write("[database]\nhost=localhost\nport=5432\nname=mydb\nuser=admin\n")

db_config = DatabaseConfig("db.ini")
db_config.validate()
db_config.display()


# ─────────────────────────────────────────────
# Q44. CSV Data Processor
# ─────────────────────────────────────────────
import csv

def analyze_salaries(filename="employees.csv"):
    try:
        with open(filename, newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        high_earners = [r for r in rows if float(r["salary"]) > 50000]
        avg_salary = sum(float(r["salary"]) for r in rows) / len(rows)

        print(f"Total employees:     {len(rows)}")
        print(f"Earning > ₹50,000:   {len(high_earners)}")
        print(f"Average salary:      ₹{avg_salary:,.2f}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

# Create sample CSV
with open("employees.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "salary"])
    writer.writeheader()
    for row in [("Arun", 45000), ("Bhanu", 78000), ("Charu", 62000), ("Dev", 91000)]:
        writer.writerow({"name": row[0], "salary": row[1]})
analyze_salaries()


# ─────────────────────────────────────────────
# Q45. Expense Tracker
# ─────────────────────────────────────────────
from datetime import datetime

def track_expenses(filename="expenses.csv"):
    try:
        current_month = datetime.now().month
        totals = {}
        with open(filename, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                date = datetime.strptime(row["date"], "%Y-%m-%d")
                if date.month == current_month:
                    cat = row["category"]
                    totals[cat] = totals.get(cat, 0) + float(row["amount"])
        print("Expense Summary (This Month):")
        for cat, total in totals.items():
            print(f"  {cat}: ₹{total:,.2f}")
    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

# Create sample CSV with current month
today = datetime.now().strftime("%Y-%m-%d")
with open("expenses.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "amount", "category"])
    writer.writeheader()
    for row in [(today, 1200, "Food"), (today, 3000, "Rent"), (today, 500, "Food")]:
        writer.writerow({"date": row[0], "amount": row[1], "category": row[2]})
track_expenses()


# ─────────────────────────────────────────────
# Q46. API Response Handler (Weather)
# ─────────────────────────────────────────────
import requests

def fetch_weather(city="Chennai"):
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        temp = data["current_condition"][0]["temp_C"]
        desc = data["current_condition"][0]["weatherDesc"][0]["value"]
        print(f"City:        {city}")
        print(f"Temperature: {temp}°C")
        print(f"Conditions:  {desc}")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("Network error: Could not connect.")
    except Exception as e:
        print(f"Error: {e}")

# fetch_weather()  # Uncomment when connected to the internet


# ─────────────────────────────────────────────
# Q47. Complete Calculator Program
# ─────────────────────────────────────────────
def calculate(a, b, op):
    try:
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError
            return a / b
        else:
            raise ValueError(f"Unknown operator: {op}")
    except ZeroDivisionError:
        return "Error: Division by zero."
    except ValueError as e:
        return f"Error: {e}"

# Demo
for a, b, op in [(10, 3, "+"), (10, 3, "-"), (10, 3, "*"), (10, 0, "/")]:
    print(f"{a} {op} {b} = {calculate(a, b, op)}")


# ─────────────────────────────────────────────
# Q48. Shopping Cart System with GST
# ─────────────────────────────────────────────
class CartItem:
    def __init__(self, name, price, quantity):
        if price <= 0 or quantity <= 0:
            raise ValueError("Price and quantity must be positive.")
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity

class ShoppingCart:
    GST_RATE = 0.18

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, name):
        self.items = [i for i in self.items if i.name != name]

    def calculate_total(self):
        return sum(i.subtotal() for i in self.items)

    def print_receipt(self):
        print("=" * 35)
        print("         RECEIPT")
        print("=" * 35)
        for item in self.items:
            print(f"{item.name:<15} ₹{item.price:>6} x {item.quantity} = ₹{item.subtotal():>7.2f}")
        subtotal = self.calculate_total()
        gst = subtotal * self.GST_RATE
        print("-" * 35)
        print(f"{'Subtotal':<20} ₹{subtotal:>10.2f}")
        print(f"{'GST (18%)':<20} ₹{gst:>10.2f}")
        print(f"{'TOTAL':<20} ₹{subtotal + gst:>10.2f}")
        print("=" * 35)

cart = ShoppingCart()
cart.add_item(CartItem("Notebook", 150, 3))
cart.add_item(CartItem("Pen Set", 80, 2))
cart.add_item(CartItem("Eraser", 20, 5))
cart.print_receipt()


# ─────────────────────────────────────────────
# Q49. Temperature Converter
# ─────────────────────────────────────────────
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return c * 9 / 5 + 32

    @staticmethod
    def fahrenheit_to_celsius(f):
        return (f - 32) * 5 / 9

    @staticmethod
    def celsius_to_kelvin(c):
        return c + 273.15

    @staticmethod
    def kelvin_to_celsius(k):
        return k - 273.15

def temperature_menu():
    conv = TemperatureConverter()
    print("\nTemperature Converter")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    print("3. Celsius → Kelvin")
    print("4. Kelvin → Celsius")
    choice = input("Choose (1-4): ").strip()
    value = float(input("Enter temperature: "))

    if choice == "1":
        print(f"{value:.2f}°C = {conv.celsius_to_fahrenheit(value):.2f}°F")
    elif choice == "2":
        print(f"{value:.2f}°F = {conv.fahrenheit_to_celsius(value):.2f}°C")
    elif choice == "3":
        print(f"{value:.2f}°C = {conv.celsius_to_kelvin(value):.2f}K")
    elif choice == "4":
        print(f"{value:.2f}K = {conv.kelvin_to_celsius(value):.2f}°C")
    else:
        print("Invalid choice.")

# temperature_menu()  # Uncomment to run interactively

# Demo (no input needed)
tc = TemperatureConverter()
print(f"25°C = {tc.celsius_to_fahrenheit(25):.2f}°F")
print(f"100°F = {tc.fahrenheit_to_celsius(100):.2f}°C")
print(f"0°C = {tc.celsius_to_kelvin(0):.2f}K")


# ─────────────────────────────────────────────
# Q50. Backup Utility
# ─────────────────────────────────────────────
import shutil
import logging

logging.basicConfig(filename="backup.log", level=logging.INFO,
                    format="%(asctime)s - %(message)s")

def backup_files(source_files, backup_dir="backup"):
    os.makedirs(backup_dir, exist_ok=True)
    backed_up = set()

    for src in source_files:
        filename = os.path.basename(src)
        if filename in backed_up:
            logging.info(f"Skipped duplicate: {filename}")
            print(f"Skipped (duplicate): {filename}")
            continue
        dest = os.path.join(backup_dir, filename)
        try:
            shutil.copy2(src, dest)
            backed_up.add(filename)
            logging.info(f"Backed up: {filename}")
            print(f"Backed up: {filename}")
        except FileNotFoundError:
            logging.error(f"File not found: {src}")
            print(f"Error: File not found – {src}")
        except PermissionError:
            logging.error(f"Permission denied: {src}")
            print(f"Error: Permission denied – {src}")

# Create dummy files and test
for name in ["file1.txt", "file2.txt"]:
    with open(name, "w") as f:
        f.write(f"Content of {name}")
backup_files(["file1.txt", "file2.txt", "file1.txt"])


# ─────────────────────────────────────────────
# Q51. URL Shortener
# ─────────────────────────────────────────────
import hashlib

class URLShortener:
    def __init__(self):
        self.store = {}

    def shorten(self, url):
        hash_code = hashlib.md5(url.encode()).hexdigest()[:6]
        self.store[hash_code] = url
        return f"short.ly/{hash_code}"

    def redirect(self, short_code):
        code = short_code.replace("short.ly/", "")
        return self.store.get(code, "URL not found.")

shortener = URLShortener()
short = shortener.shorten("https://www.example.com/some/long/path")
print(f"Shortened: {short}")
print(f"Original:  {shortener.redirect(short)}")


# ─────────────────────────────────────────────
# Q52. Gradebook System
# ─────────────────────────────────────────────
import json

gradebook = {}

def add_grade(student, grade):
    if not (0 <= grade <= 100):
        print("Invalid grade. Must be 0–100.")
        return
    gradebook.setdefault(student, []).append(grade)

def calculate_gpa(student):
    grades = gradebook.get(student, [])
    return sum(grades) / len(grades) if grades else 0

def save_gradebook(path="gradebook.json"):
    with open(path, "w") as f:
        json.dump(gradebook, f, indent=2)
    print(f"Gradebook saved to {path}")

def load_gradebook(path="gradebook.json"):
    global gradebook
    try:
        with open(path, "r") as f:
            gradebook = json.load(f)
        print("Gradebook loaded.")
    except FileNotFoundError:
        print("No saved gradebook found.")

def class_average():
    all_grades = [g for grades in gradebook.values() for g in grades]
    return sum(all_grades) / len(all_grades) if all_grades else 0

add_grade("Ananya", 88)
add_grade("Ananya", 92)
add_grade("Rohan", 75)
add_grade("Rohan", 101)   # Invalid
print(f"Ananya GPA: {calculate_gpa('Ananya'):.2f}")
print(f"Class Average: {class_average():.2f}")
save_gradebook()


# ─────────────────────────────────────────────
# Q53. Task Scheduler
# ─────────────────────────────────────────────
from datetime import datetime

class Task:
    def __init__(self, title, due_date_str, priority):
        self.title = title
        self.due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
        self.priority = priority

    def is_overdue(self):
        return self.due_date < datetime.now()

    def __str__(self):
        status = "OVERDUE" if self.is_overdue() else "Pending"
        return f"[{status}] {self.title} | Due: {self.due_date.date()} | Priority: {self.priority}"

tasks = [
    Task("Submit report", "2024-06-01", "High"),
    Task("Code review", "2027-07-15", "Medium"),
    Task("Team meeting", "2024-05-20", "Low"),
    Task("Deploy update", "2027-08-01", "High"),
]

tasks.sort(key=lambda t: t.due_date)
print("Task Schedule:")
for t in tasks:
    print(" ", t)

overdue = [t for t in tasks if t.is_overdue()]
print(f"\nOverdue tasks: {len(overdue)}")


# ─────────────────────────────────────────────
# Q54. Inventory Manager
# ─────────────────────────────────────────────
class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def __str__(self):
        return f"{self.name} (stock: {self.stock})"

class Perishable(Product):
    def __init__(self, name, stock, expiry_days):
        super().__init__(name, stock)
        self.expiry_days = expiry_days

    def __str__(self):
        return f"[Perishable] {super().__str__()} | Expires in {self.expiry_days} days"

class Electronics(Product):
    def __init__(self, name, stock, warranty_years):
        super().__init__(name, stock)
        self.warranty_years = warranty_years

    def __str__(self):
        return f"[Electronics] {super().__str__()} | {self.warranty_years}yr warranty"

LOW_STOCK_THRESHOLD = 5

inventory = {
    "Milk": Perishable("Milk", 3, 2),
    "Laptop": Electronics("Laptop", 8, 1),
    "Bread": Perishable("Bread", 2, 1),
    "Headphones": Electronics("Headphones", 4, 2),
}

low_stock_alerts = {name for name, prod in inventory.items()
                    if prod.stock < LOW_STOCK_THRESHOLD}

print("Inventory Summary:")
for prod in inventory.values():
    print(" ", prod)
print(f"\nLow-stock alerts: {low_stock_alerts}")


# ─────────────────────────────────────────────
# Q55. Budget Planner (with matplotlib chart)
# ─────────────────────────────────────────────
# pip install matplotlib

try:
    import matplotlib.pyplot as plt

    class Category:
        def __init__(self, name, limit):
            self.name = name
            self.limit = limit
            self.spent = 0

        def add_expense(self, amount):
            self.spent += amount
            if self.spent > self.limit:
                print(f"ALERT: '{self.name}' exceeded budget! "
                      f"(₹{self.spent} > ₹{self.limit})")

    categories = {
        "Food":      Category("Food", 5000),
        "Transport": Category("Transport", 2000),
        "Shopping":  Category("Shopping", 3000),
        "Utilities": Category("Utilities", 1500),
    }

    expenses = [
        ("Food", 1200), ("Transport", 500), ("Food", 2000),
        ("Shopping", 3500), ("Utilities", 800), ("Food", 2200),
    ]

    for cat_name, amount in expenses:
        if cat_name in categories:
            categories[cat_name].add_expense(amount)

    names  = [c.name  for c in categories.values()]
    spends = [c.spent for c in categories.values()]

    plt.figure(figsize=(6, 6))
    plt.pie(spends, labels=names, autopct="%1.1f%%", startangle=140)
    plt.title("Monthly Budget Breakdown")
    plt.tight_layout()
    plt.savefig("budget_chart.png")
    plt.show()
    print("Chart saved as budget_chart.png")

except ImportError:
    print("matplotlib not installed. Run: pip install matplotlib")

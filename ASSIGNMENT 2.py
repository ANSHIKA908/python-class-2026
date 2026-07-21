Q1. Functions, Loops, Lists, Strings — Character Frequency Counter
# ---------------------------------------------------------------------------
class CharacterFrequencyCounter:
@staticmethod
def count_characters(text):
# STEP 1: Set up an empty dictionary to hold letter counts
freq = {}
# STEP 2: Go through every character, lowercased, so &#39;A&#39; and &#39;a&#39;
# are treated as the same character
for ch in text.lower():
# STEP 3: Ignore spaces, digits and special characters —
# only alphabetic characters are counted
if ch.isalpha():
if ch in freq:
freq[ch] += 1
else:
freq[ch] = 1
# STEP 4: Return the dictionary with keys in alphabetical order
return {key: freq[key] for key in sorted(freq)}
@staticmethod
def demonstrate():
print(&quot;1. Counting characters in a normal sentence&quot;)
result = CharacterFrequencyCounter.count_characters(&quot;Hello World 123!!&quot;)
print(f&quot; Result: {result}&quot;)
print(&quot;2. Edge case: string with no alphabetic characters&quot;)

empty_result = CharacterFrequencyCounter.count_characters(&quot;123 !!! ###&quot;)
print(f&quot; Result: {empty_result}&quot;)

# ---------------------------------------------------------------------------
# Q2. Classes, Objects, Encapsulation — Library Book Management System
# ---------------------------------------------------------------------------
class Book:
def __init__(self, book_id, title, author, total_copies):
self.book_id = book_id
self.title = title
self.author = author
self.total_copies = total_copies
# available_copies starts out equal to total_copies
self.available_copies = total_copies
def borrow_book(self):
# If at least one copy is available, lend it out
if self.available_copies &gt; 0:
self.available_copies -= 1
print(&quot;Book borrowed successfully.&quot;)
else:
print(&quot;No copies available.&quot;)
def return_book(self):
# A copy can only be returned if some copies are currently out
if self.available_copies &lt; self.total_copies:
self.available_copies += 1
print(&quot;Book returned successfully.&quot;)
else:
print(&quot;All copies are already in the library.&quot;)
def display_details(self):
print(f&quot;Book ID : {self.book_id}&quot;)
print(f&quot;Title : {self.title}&quot;)
print(f&quot;Author : {self.author}&quot;)
print(f&quot;Available Copies : {self.available_copies}/{self.total_copies}&quot;)

class LibrarySystemDemo:
@staticmethod
def demonstrate():

# STEP 1: Create a book object
print(&quot;1. Creating book object&quot;)
book1 = Book(101, &quot;Python Programming&quot;, &quot;Pavan Kumar&quot;, 3)
# STEP 2: Display initial details
print(&quot;2. Display details&quot;)
book1.display_details()
# STEP 3: Borrow twice
print(&quot;3. Borrow twice&quot;)
book1.borrow_book()
book1.borrow_book()
# STEP 4: Display details again
print(&quot;4. Display details&quot;)
book1.display_details()
# STEP 5: Borrow twice more (second one should fail — no copies left)
print(&quot;5. Borrow twice&quot;)
book1.borrow_book()
book1.borrow_book()
# STEP 6: Return one copy
print(&quot;6. Return once&quot;)
book1.return_book()
# STEP 7: Display final details
print(&quot;7. Display details&quot;)
book1.display_details()
# STEP 8: Edge case — returning a book when all copies are already in
print(&quot;8. Edge case: returning a book that&#39;s already fully stocked&quot;)
book2 = Book(102, &quot;Data Structures&quot;, &quot;Narasimha Karumanchi&quot;, 1)
book2.return_book()

# ---------------------------------------------------------------------------
# Q3. Inheritance, Polymorphism, Composition — Employee Payroll Management
# ---------------------------------------------------------------------------
class Employee:
def __init__(self, employee_id, name):
self.employee_id = employee_id
self.name = name

def calculate_salary(self):
# Must be overridden by every child class
raise NotImplementedError(&quot;Subclasses must implement calculate_salary()&quot;)

class FullTimeEmployee(Employee):
def __init__(self, employee_id, name, monthly_salary):
super().__init__(employee_id, name)
self.monthly_salary = monthly_salary
def calculate_salary(self):
return self.monthly_salary

class PartTimeEmployee(Employee):
def __init__(self, employee_id, name, hours_worked, hourly_rate):
super().__init__(employee_id, name)
self.hours_worked = hours_worked
self.hourly_rate = hourly_rate
def calculate_salary(self):
return self.hours_worked * self.hourly_rate

class ContractEmployee(Employee):
def __init__(self, employee_id, name, project_amount, bonus):
super().__init__(employee_id, name)
self.project_amount = project_amount
self.bonus = bonus
def calculate_salary(self):
return self.project_amount + self.bonus

class Payroll:
def __init__(self):
self.employees = []
def add_employee(self, employee):

self.employees.append(employee)
def generate_payroll(self):
total_payroll = 0
for emp in self.employees:
# Polymorphism: each employee type calculates its own salary,
# no isinstance() checks needed anywhere
salary = emp.calculate_salary()
total_payroll += salary
print(f&quot;Employee ID : {emp.employee_id}&quot;)
print(f&quot;Name : {emp.name}&quot;)
print(f&quot;Salary : \u20b9{salary}&quot;)
print()
print(f&quot;Total Payroll = \u20b9{total_payroll}&quot;)

class PayrollSystemDemo:
@staticmethod
def demonstrate():
# STEP 1: Create employees of each type
print(&quot;1. Creating Full Time, Part Time, and Contract employees&quot;)
e1 = FullTimeEmployee(&quot;E101&quot;, &quot;Anand&quot;, 60000)
e2 = PartTimeEmployee(&quot;E102&quot;, &quot;Iksha&quot;, 120, 150)
e3 = ContractEmployee(&quot;E103&quot;, &quot;Chinmayi&quot;, 45000, 5000)
# STEP 2: Add them all to the Payroll&#39;s single employee list
print(&quot;2. Adding employees to Payroll&quot;)
payroll = Payroll()
payroll.add_employee(e1)
payroll.add_employee(e2)
payroll.add_employee(e3)
# STEP 3: Generate the payroll report
print(&quot;3. Generating payroll report&quot;)
payroll.generate_payroll()
# STEP 4: Edge case — base Employee.calculate_salary() is not
# implemented on purpose, proving every subclass MUST override it
print(&quot;4. Edge case: calling calculate_salary() on the base class&quot;)
try:
base_emp = Employee(&quot;E999&quot;, &quot;Unassigned&quot;)
base_emp.calculate_salary()

except NotImplementedError as e:
print(f&quot; Expected
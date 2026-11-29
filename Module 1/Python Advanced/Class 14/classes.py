"""
================================================================
 Module 1 - Python Advanced | Class 14: Classes, Objects & Constructors
================================================================

OOP = OBJECT ORIENTED PROGRAMMING

Until now we stored data in variables / dictionaries and wrote
separate functions to work on that data. As programs grow, that
becomes messy. OOP lets us keep the DATA and the FUNCTIONS that
work on it TOGETHER in one place, called a CLASS.

    CLASS  -> a BLUEPRINT / template      e.g. the design of a car
    OBJECT -> a real thing made from it   e.g. your Honda Civic, my Corolla

    One class  ->  MANY objects (each with its own data)

Real-life example: a "Student" form at admission.
    The FORM (blank)        = class     (it has fields: name, roll no, marks)
    Each FILLED form        = object    (Ali, 101, 85) (Sara, 102, 92) ...

Two words you will hear a lot:
    ATTRIBUTES -> data stored in an object   (name, age, marks)  -> "what it HAS"
    METHODS    -> functions inside a class   (study(), greet())  -> "what it DOES"

Topics covered in this file:
    1. Why do we need classes?
    2. Creating a class and an object
    3. Attributes - adding data to objects
    4. The constructor: __init__()
    5. What is 'self'?
    6. Constructors with default values
    7. Methods - functions inside a class
    8. Changing and deleting attributes
    9. Class attributes vs instance attributes
   10. __str__() - printing an object nicely
   11. Many objects: storing objects in a list
   12. Practice examples
   13. Exercises for you

Suggested plan for a 90-minute class:
    00-10 min : Sections 1-2   (why classes, class vs object)
    10-20 min : Section 3      (attributes)
    20-45 min : Sections 4-6   (constructor, self, default values) <- MAIN TOPIC
    45-60 min : Sections 7-8   (methods, changing attributes)
    60-70 min : Sections 9-11  (class attributes, __str__, list of objects)
    70-85 min : Section 12     (practice examples - build them live)
    85-90 min : Section 13     (exercises / Q&A)
"""


# ==============================================================
# 1. WHY DO WE NEED CLASSES?
# ==============================================================
# Let's store 3 students WITHOUT classes, using dictionaries:

student1 = {'name': 'Ali', 'roll_no': 101, 'marks': 85}
student2 = {'name': 'Sara', 'roll_no': 102, 'marks': 92}
student3 = {'name': 'Bilal', 'roll_no': 103, 'mark': 70}    # typo: 'mark' !

def show_student(s):
    print(s['name'], '-', s['roll_no'], '-', s['marks'])

show_student(student1)
show_student(student2)
# show_student(student3)    # KeyError: 'marks'  -> because of the typo!

# Problems:
#   - Nothing forces every student to have the SAME keys
#   - Data (the dict) and actions (the function) live separately
#   - With 50 functions and 1000 students this gets very messy
#
# A CLASS solves all of this. Let's see how.
print()


# ==============================================================
# 2. CREATING A CLASS AND AN OBJECT
# ==============================================================
# SYNTAX:
#
#   class ClassName:        <- keyword 'class', name, colon
#       ...body...          <- indented, like functions and loops
#
# Naming rule: class names use PascalCase -> Student, BankAccount, Car
# (Each word starts with a CAPITAL letter, no underscores.)

class Car:
    pass            # an empty class (pass = "nothing here yet", Class 10)

# Creating an OBJECT (also called an INSTANCE) = call the class like a function
car1 = Car()
car2 = Car()

print(type(car1))           # <class '__main__.Car'>
print(car1)                 # <__main__.Car object at 0x...>  (its memory address)
print(car1 == car2)         # False -> two DIFFERENT objects from the same class
print()


# ==============================================================
# 3. ATTRIBUTES - ADDING DATA TO OBJECTS
# ==============================================================
# We can attach data to an object with a dot:   object.attribute = value

car1.brand = 'Honda'
car1.color = 'White'

car2.brand = 'Toyota'
car2.color = 'Black'

print(car1.brand, car1.color)       # Honda White
print(car2.brand, car2.color)       # Toyota Black

# PROBLEM: we have to add attributes one by one, for EVERY object,
# and it's easy to forget one:
car3 = Car()
car3.brand = 'Suzuki'
# print(car3.color)     # AttributeError: 'Car' object has no attribute 'color'
#
# We need a way to say: "EVERY car MUST get a brand and a color when
# it is created." That is exactly what a CONSTRUCTOR does.
print()


# ==============================================================
# 4. THE CONSTRUCTOR: __init__()
# ==============================================================
# A CONSTRUCTOR is a special method that runs AUTOMATICALLY
# every time a new object is created.
#
# In Python the constructor is always called  __init__
#   (2 underscores + init + 2 underscores, called "dunder init")
#
#   class ClassName:
#       def __init__(self, param1, param2):
#           self.param1 = param1
#           self.param2 = param2
#
# Its job: set up the object's starting data (INITIALIZE it).

class Car:
    def __init__(self, brand, color):
        print('  -> Constructor is running... building a new car!')
        self.brand = brand          # save the value INSIDE the object
        self.color = color

car1 = Car('Honda', 'White')        # __init__ runs automatically here
car2 = Car('Toyota', 'Black')       # and again here

print(car1.brand, car1.color)       # Honda White
print(car2.brand, car2.color)       # Toyota Black

# Now Python FORCES us to give a brand and a color:
# car3 = Car('Suzuki')
#   TypeError: Car.__init__() missing 1 required positional argument: 'color'

# What happens when we write  Car('Honda', 'White') ?
#   1. Python creates a new, empty Car object
#   2. Python calls  __init__(that_new_object, 'Honda', 'White')
#   3. __init__ stores brand and color inside it
#   4. The ready object is returned and saved in car1
print()

# Keyword arguments work too (just like normal functions, Class 10)
car3 = Car(color='Red', brand='Suzuki')
print(car3.brand, car3.color)       # Suzuki Red
print()


# ==============================================================
# 5. WHAT IS 'self'?
# ==============================================================
# 'self' means "THIS object" - the object we are working on right now.
#
#   car1 = Car('Honda', 'White')   -> inside __init__, self IS car1
#   car2 = Car('Toyota', 'Black')  -> inside __init__, self IS car2
#
# That's how one class can create many objects with DIFFERENT data:
#   self.brand = brand   means   "store brand inside THIS object"
#
# Rules about self:
#   - It must be the FIRST parameter of every method in the class
#   - You DON'T pass it yourself - Python passes it automatically
#   - 'self' is just a name (a convention). Always use 'self'.
#
# Common confusion:
#   self.brand = brand
#   ^^^^^^^^^^   ^^^^^
#   attribute    parameter (the value passed in)
#   (lives in    (lives only while __init__ runs,
#    the object)  then it's gone)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print('  self is the object at:', id(self))

p1 = Person('Uzair', 26)
print('  p1 is the object at     :', id(p1))     # SAME number -> self IS p1
print()


# ==============================================================
# 6. CONSTRUCTORS WITH DEFAULT VALUES
# ==============================================================
# Just like functions, constructor parameters can have defaults.
# If no value is given, the default is used.

class Student:
    def __init__(self, name, roll_no, marks=0, city='Karachi'):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.city = city
        self.courses = []           # an attribute NOT from a parameter:
                                    # every student starts with no courses

s1 = Student('Ali', 101, 85)
s2 = Student('Sara', 102, 92, 'Lahore')
s3 = Student('Bilal', 103)                  # marks=0, city='Karachi'

print(s1.name, s1.marks, s1.city)           # Ali 85 Karachi
print(s2.name, s2.marks, s2.city)           # Sara 92 Lahore
print(s3.name, s3.marks, s3.city)           # Bilal 0 Karachi
print(s3.courses)                           # []

# The constructor can also CALCULATE attributes from the inputs
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        self.area = length * width              # calculated
        self.is_square = (length == width)      # calculated

r = Rectangle(5, 5)
print('Area:', r.area, '| Square?', r.is_square)     # Area: 25 | Square? True
print()

# The constructor can CHECK the inputs too (raise from Class 12)
class Product:
    def __init__(self, name, price):
        if price < 0:
            raise ValueError('Price cannot be negative')
        self.name = name
        self.price = price

pen = Product('Pen', 50)
print(pen.name, pen.price)
try:
    broken = Product('Book', -100)
except ValueError as e:
    print('Could not create product:', e)
print()


# ==============================================================
# 7. METHODS - FUNCTIONS INSIDE A CLASS
# ==============================================================
# A METHOD is a function defined inside a class.
# It always takes 'self' first, so it can use the object's data.
# Call it with a dot:   object.method()

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):                         # method with no extra parameters
        print(self.name, 'says: Woof! Woof!')

    def introduce(self):
        print('I am', self.name, 'and I am a', self.breed)

    def fetch(self, item):                  # method with an extra parameter
        print(self.name, 'fetched the', item)

    def human_years(self, dog_age):         # method that RETURNS a value
        return dog_age * 7

dog1 = Dog('Moti', 'German Shepherd')
dog2 = Dog('Sheru', 'Labrador')

dog1.bark()                     # Moti says: Woof! Woof!
dog2.bark()                     # Sheru says: Woof! Woof!
dog1.introduce()
dog2.fetch('ball')
print('In human years:', dog1.human_years(3))     # 21

# dog1.bark()  is really  Dog.bark(dog1)  -> that's how self = dog1
Dog.bark(dog1)
print()


# ==============================================================
# 8. CHANGING AND DELETING ATTRIBUTES
# ==============================================================
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, percent):          # a method that CHANGES data
        self.salary = self.salary + self.salary * percent / 100

emp = Employee('Hina', 100000)
print(emp.name, emp.salary)         # Hina 100000

# Change directly
emp.salary = 120000
print(emp.name, emp.salary)         # Hina 120000

# Change through a method (the better way - the rule lives in ONE place)
emp.give_raise(10)
print(emp.name, emp.salary)         # Hina 132000.0

# Add a new attribute to ONE object only
emp.department = 'IT'
print(emp.department)

# Delete an attribute
del emp.department
# print(emp.department)     # AttributeError

# Useful built-ins:
print(hasattr(emp, 'salary'))       # True  - does it have this attribute?
print(getattr(emp, 'name'))         # Hina  - get an attribute by its name
print(emp.__dict__)                 # ALL attributes as a dictionary!
print()


# ==============================================================
# 9. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES
# ==============================================================
#   INSTANCE attribute -> self.x inside __init__
#                         DIFFERENT for each object (name, marks)
#   CLASS attribute    -> written directly inside the class
#                         SHARED by ALL objects (school name, counter)

class Pakistani:
    country = 'Pakistan'            # CLASS attribute - same for everyone
    count = 0                       # shared counter

    def __init__(self, name, city):
        self.name = name            # INSTANCE attributes - different for each
        self.city = city
        Pakistani.count += 1        # update the SHARED counter

a = Pakistani('Ahmed', 'Karachi')
b = Pakistani('Fatima', 'Lahore')
c = Pakistani('Usman', 'Peshawar')

print(a.name, a.city, a.country)        # Ahmed Karachi Pakistan
print(b.name, b.city, b.country)        # Fatima Lahore Pakistan
print('People created:', Pakistani.count)    # 3

# Changing a CLASS attribute changes it for EVERYONE
Pakistani.country = 'Islamic Republic of Pakistan'
print(a.country)
print(c.country)
print()


# ==============================================================
# 10. __str__() - PRINTING AN OBJECT NICELY
# ==============================================================
# print(object) normally shows  <__main__.Book object at 0x...>  (ugly!)
# If a class has a __str__ method, print() uses it instead.
# __str__ must RETURN a string.

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f'"{self.title}" by {self.author} ({self.pages} pages)'

book = Book('Python Crash Course', 'Eric Matthes', 544)
print(book)             # "Python Crash Course" by Eric Matthes (544 pages)
print(str(book))        # same thing
print()

# __init__ and __str__ are called "DUNDER" (Double UNDERscore) or
# "MAGIC" methods. Python calls them automatically at the right time:
#   __init__ -> when an object is CREATED
#   __str__  -> when an object is PRINTED


# ==============================================================
# 11. MANY OBJECTS: STORING OBJECTS IN A LIST
# ==============================================================
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return 'A+'
        elif self.marks >= 80:
            return 'A'
        elif self.marks >= 70:
            return 'B'
        elif self.marks >= 50:
            return 'C'
        return 'F'

    def __str__(self):
        return f'{self.name:<8} {self.marks:>3}  Grade: {self.grade()}'

students = [
    Student('Ali', 85),
    Student('Sara', 95),
    Student('Bilal', 45),
    Student('Hina', 72),
]

print('--- Result Card ---')
for s in students:
    print(s)

# Find the topper (max with a lambda, Class 11)
topper = max(students, key=lambda s: s.marks)
print('Topper:', topper.name)

# Class average
total = 0
for s in students:
    total += s.marks
print('Class average:', total / len(students))

# Compare with Section 1: same job, but now every student is GUARANTEED
# to have name and marks, and the grade() logic lives with the data.
print()


# ==============================================================
# 12. PRACTICE EXAMPLES
# ==============================================================

# --- Example 1: Bank Account ---
class BankAccount:
    bank_name = 'Python Bank'               # class attribute

    def __init__(self, owner, balance=0):   # constructor with default
        self.owner = owner
        self.balance = balance
        self.history = []                   # starts empty for every account

    def deposit(self, amount):
        if amount <= 0:
            print('  Deposit must be more than 0')
            return
        self.balance += amount
        self.history.append(f'+{amount}')
        print(f'  Deposited Rs. {amount}. Balance: Rs. {self.balance}')

    def withdraw(self, amount):
        if amount > self.balance:
            print(f'  Not enough balance! You have Rs. {self.balance}')
            return
        self.balance -= amount
        self.history.append(f'-{amount}')
        print(f'  Withdrew Rs. {amount}. Balance: Rs. {self.balance}')

    def __str__(self):
        return f'{self.bank_name} | {self.owner} | Rs. {self.balance}'

acc1 = BankAccount('Uzair', 5000)
acc2 = BankAccount('Ayesha')                # balance = 0 by default

print(acc1)
acc1.deposit(2000)
acc1.withdraw(10000)
acc1.withdraw(1500)
print('History:', acc1.history)
print(acc2)
print()


# --- Example 2: Shopping Cart ---
class ShoppingCart:
    def __init__(self, customer):
        self.customer = customer
        self.items = {}                     # item name -> price

    def add_item(self, name, price):
        self.items[name] = price
        print(f'  Added {name} (Rs. {price})')

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]
            print(f'  Removed {name}')
        else:
            print(f'  {name} is not in the cart')

    def total(self):
        return sum(self.items.values())

cart = ShoppingCart('Sara')
cart.add_item('Shoes', 4500)
cart.add_item('Bag', 2500)
cart.add_item('Watch', 8000)
cart.remove_item('Bag')
cart.remove_item('Phone')
print(f'{cart.customer} has to pay Rs. {cart.total()}')
print()


# --- Example 3: A simple AI Agent (connects to our Agentic AI course!) ---
class Agent:
    def __init__(self, name, role, tools=None):
        self.name = name
        self.role = role
        # Use None as the default for a list, then create the list here.
        # (Never write tools=[] as a default - all objects would SHARE it!)
        self.tools = tools if tools is not None else []
        self.memory = []

    def add_tool(self, tool):
        self.tools.append(tool)

    def remember(self, message):
        self.memory.append(message)

    def introduce(self):
        tools = ', '.join(self.tools) if self.tools else 'no tools yet'
        print(f'  Hi! I am {self.name}, a {self.role}. My tools: {tools}')

    def __str__(self):
        return f'Agent({self.name}, {len(self.tools)} tools, {len(self.memory)} memories)'

helper = Agent('Zara', 'customer support agent')
helper.introduce()
helper.add_tool('search_orders')
helper.add_tool('send_email')
helper.remember('Customer Ali asked about order #123')
helper.introduce()

researcher = Agent('Nova', 'research agent', ['web_search'])
researcher.introduce()

print(helper)
print(researcher)


# ==============================================================
# 13. EXERCISES FOR YOU
# ==============================================================
# Try these yourself. Each one needs a class WITH a constructor.
#
# 1. Circle
#    - Constructor takes 'radius'
#    - Methods: area()  -> 3.14 * r * r
#               perimeter() -> 2 * 3.14 * r
#    - Create 2 circles and print their area and perimeter
#
# 2. Mobile
#    - Constructor takes brand, model, price, and battery=100 (default)
#    - Method use(hours) -> reduces battery by 10 per hour (not below 0)
#    - Method charge()   -> battery back to 100
#    - Add __str__ to print: "Samsung A54 | Rs. 95000 | Battery: 70%"
#
# 3. Library
#    - Constructor takes the library name; starts with an empty list of books
#    - Methods: add_book(title), remove_book(title), show_books()
#    - Count how many Library objects were created using a CLASS attribute
#
# 4. Challenge: Quiz
#    - Constructor takes a player name; score starts at 0
#    - Method ask(question, correct_answer, user_answer)
#      adds 1 to the score if the answer is correct
#    - Method result() prints "Ali scored 3/5"

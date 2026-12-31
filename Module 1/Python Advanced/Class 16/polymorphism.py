"""
================================================================
 Module 1 - Python Advanced | Class 16: Polymorphism
================================================================

POLYMORPHISM = "POLY" (many) + "MORPH" (forms)
             = the SAME action works in DIFFERENT ways
               depending on WHO is doing it.

Real-life example: the word "drive".
    You drive a CAR      -> steering wheel + pedals
    You drive a BIKE     -> handle + kick
    You drive a BOAT     -> rudder + engine
    Same word "drive", different way of doing it.

Another one: a "Pay" button at checkout.
    Pay by CASH   -> count the notes
    Pay by CARD   -> swipe and enter PIN
    Pay by WALLET -> scan the QR code
    The shop just says "pay()". It doesn't care HOW you pay.

In Python:
    Different classes have a method with the SAME NAME (e.g. area()),
    and each class does it in its OWN way. So we can write code like:

        for shape in shapes:
            shape.area()        # works for Circle, Rectangle, Square...

    ...without checking which class each object belongs to.

Why is this useful?
    - Less if/elif code:  no  "if type is Circle ... elif type is Square ..."
    - Easy to extend: add a new class with the same method name, and
      the old code works with it without any changes.
    - This is exactly how AI agents use TOOLS: every tool has a run()
      method, and the agent just calls tool.run() (see section 9).

Topics covered in this file:
    1. Polymorphism you already know (len, +)
    2. Polymorphism with unrelated classes (duck typing)
    3. Polymorphism with inheritance (method overriding)
    4. A parent method that calls the child's version
    5. Example: online store products
    6. Example: employees (override only what changes)
    7. Operator overloading: __add__, __len__, __eq__, __str__
    8. Forcing children to write a method (NotImplementedError)
    9. Example: tools for an AI agent 🤖
   10. Method overloading? (Python's way)
   11. Common mistakes
   12. Exercises for you

Suggested plan for a 90-minute class:
    00-10 min : Section 1        (polymorphism you already know)
    10-25 min : Section 2        (duck typing)
    25-45 min : Sections 3-4     (overriding, parent calls child)  <- MAIN TOPIC
    45-55 min : Sections 5-6     (store, employees)
    55-70 min : Section 7        (operator overloading)
    70-85 min : Sections 8-9     (NotImplementedError, AI agent tools)
    85-90 min : Sections 10-12   (overloading note, mistakes, exercises)
"""

import math


# ==============================================================
# 1. POLYMORPHISM YOU ALREADY KNOW
# ==============================================================
# You have been using polymorphism since Class 2 without knowing it!

print('=' * 20, '1. Built-in polymorphism', '=' * 20)

# len() works on many different types, and each type counts in its own way:
print(len('Agentic'))                   # 7 -> counts characters
print(len([10, 20, 30]))                # 3 -> counts items
print(len({'name': 'Ali', 'age': 20}))  # 2 -> counts keys

# The + operator also means different things for different types:
print(5 + 10)                           # 15         -> adds numbers
print('Agentic' + ' AI')                # Agentic AI -> joins strings
print([1, 2] + [3, 4])                  # [1, 2, 3, 4] -> joins lists

# Same function / operator  ->  different behaviour  ->  POLYMORPHISM


# ==============================================================
# 2. POLYMORPHISM WITH UNRELATED CLASSES (DUCK TYPING)
# ==============================================================
# These 3 classes are NOT related (no inheritance), but they all
# have a method with the SAME name: speak().
#
# "If it walks like a duck and quacks like a duck, it's a duck."
# Python doesn't care WHAT CLASS an object is. It only cares whether
# the object HAS the method we are calling. This is called DUCK TYPING.

class Dog:
    def speak(self):
        return 'Woof!'


class Cat:
    def speak(self):
        return 'Meow!'


class Robot:
    def speak(self):
        return 'Beep boop. I am an AI.'


def make_it_talk(thing):
    # This function works with ANY object that has a speak() method
    print(f'{type(thing).__name__:<6} says: {thing.speak()}')


print('\n' + '=' * 20, '2. Duck typing', '=' * 20)
for thing in [Dog(), Cat(), Robot()]:
    make_it_talk(thing)


# ==============================================================
# 3. POLYMORPHISM WITH INHERITANCE (METHOD OVERRIDING)
# ==============================================================
# This is the most common kind. The PARENT defines a method,
# and each CHILD OVERRIDES it (writes its own version).
# (You saw overriding in Class 15. Polymorphism is WHY we do it.)

class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0                    # a general shape has no formula

    def describe(self):
        # describe() is written ONCE in the parent, but it calls
        # self.area(), which runs the CHILD's version! (see section 4)
        print(f'{self.name} has area {round(self.area(), 2)}')


class Rectangle(Shape):
    def __init__(self, length, width):
        super().__init__('Rectangle')
        self.length = length
        self.width = width

    def area(self):                 # OVERRIDES Shape.area()
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        super().__init__('Circle')
        self.radius = radius

    def area(self):                 # OVERRIDES Shape.area()
        return math.pi * self.radius ** 2


class Square(Rectangle):            # a Square IS A Rectangle
    def __init__(self, side):
        super().__init__(side, side)
        self.name = 'Square'        # area() is inherited from Rectangle


print('\n' + '=' * 20, '3. Method overriding', '=' * 20)
a = Shape('Unknown shape')
print(a.area())                     # 0 -> Shape's own version

b = Rectangle(25, 56)
print(b.area())                     # 1400 -> Rectangle's version

c = Circle(47)
print(round(c.area(), 2))           # 6939.78 -> Circle's version

# The polymorphism part: ONE loop, ONE method name, many classes
shapes = [Rectangle(4, 5), Circle(3), Square(6)]
for shape in shapes:
    print(shape.name, '->', round(shape.area(), 2))

# Without polymorphism we would need ugly code like this:
#   for shape in shapes:
#       if type(shape) == Rectangle:  area = shape.length * shape.width
#       elif type(shape) == Circle:   area = 3.14 * shape.radius ** 2
#       elif ...                      (one more elif for EVERY new shape!)


# ==============================================================
# 4. A PARENT METHOD THAT CALLS THE CHILD'S VERSION
# ==============================================================
# Look at Shape.describe() again. It is written only ONCE, in Shape.
# But inside it calls self.area(), and 'self' is the REAL object
# (a Rectangle, Circle or Square), so the CHILD's area() runs.

print('\n' + '=' * 20, '4. Parent calls child', '=' * 20)
a.describe()        # Unknown shape has area 0
b.describe()        # Rectangle has area 1400
c.describe()        # Circle has area 6939.78
Square(6).describe()

# Total area of all shapes - works no matter which shapes are in the list
total = sum(shape.area() for shape in shapes)
print('Total area:', round(total, 2))


# ==============================================================
# 5. EXAMPLE: ONLINE STORE PRODUCTS
# ==============================================================
# Every product has a final_price(), but each type calculates it
# differently. The cart doesn't care. It just calls final_price().

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def final_price(self):
        return self.price

    def __str__(self):
        # :<12 means "left-align in 12 spaces", which makes a neat column
        return f'{self.name:<12} Rs. {self.final_price()}'


class DiscountedProduct(Product):
    def __init__(self, name, price, discount_percent):
        super().__init__(name, price)
        self.discount_percent = discount_percent

    def final_price(self):          # OVERRIDE: subtract the discount
        return self.price - (self.price * self.discount_percent / 100)


class ImportedProduct(Product):
    def __init__(self, name, price, tax_percent=17):
        super().__init__(name, price)
        self.tax_percent = tax_percent

    def final_price(self):          # OVERRIDE: add the import tax
        return self.price + (self.price * self.tax_percent / 100)


print('\n' + '=' * 20, '5. Online Store', '=' * 20)
cart = [
    Product('Notebook', 200),
    DiscountedProduct('Shoes', 5000, 20),
    ImportedProduct('Headphones', 10000),
]
for item in cart:
    print(item)         # __str__ is inherited, but final_price() is overridden

print('Cart total: Rs.', sum(item.final_price() for item in cart))


# ==============================================================
# 6. EXAMPLE: EMPLOYEES (OVERRIDE ONLY WHAT CHANGES)
# ==============================================================
# A child only needs to override a method if it behaves DIFFERENTLY.
# If the behaviour is the same, just inherit it. Don't copy-paste!

class Employee:
    def __init__(self, name):
        self.name = name
        self.role = 'Employee'

    def describe(self):
        print(f'{self.name} - Role: {self.role}')

    def daily_task(self):
        return 'Completes assigned tasks'


class Manager(Employee):
    def __init__(self, name, team_size):
        super().__init__(name)
        self.role = 'Manager'           # describe() will now show 'Manager'
        self.team_size = team_size

    def daily_task(self):               # OVERRIDE: a manager works differently
        return f'Leads a team of {self.team_size} people'


class Intern(Employee):
    def __init__(self, name):
        super().__init__(name)
        self.role = 'Intern'
    # no daily_task() here, so the Intern uses Employee's version


print('\n' + '=' * 20, '6. Employees', '=' * 20)
staff = [Employee('Ali'), Manager('Sara', 6), Intern('Bilal')]
for person in staff:
    person.describe()                   # inherited by all, written once
    print('   Task:', person.daily_task())


# ==============================================================
# 7. OPERATOR OVERLOADING: __add__, __len__, __eq__, __str__
# ==============================================================
# In section 1, + worked differently for numbers, strings and lists.
# We can teach + (and other operators) to work with OUR classes too,
# using special "dunder" (double underscore) methods:
#
#   | You write   | Python calls      |
#   |-------------|-------------------|
#   | print(obj)  | obj.__str__()     |  <- you met this in Class 14
#   | a + b       | a.__add__(b)      |
#   | len(obj)    | obj.__len__()     |
#   | a == b      | a.__eq__(b)       |
#   | a > b       | a.__gt__(b)       |

class Money:
    def __init__(self, rupees):
        self.rupees = rupees

    def __add__(self, other):           # Money + Money -> new Money
        return Money(self.rupees + other.rupees)

    def __gt__(self, other):            # Money > Money
        return self.rupees > other.rupees

    def __eq__(self, other):            # Money == Money
        return self.rupees == other.rupees

    def __str__(self):
        return f'Rs. {self.rupees}'


class Playlist:
    def __init__(self, name, songs):
        self.name = name
        self.songs = songs

    def __len__(self):                  # len(playlist) -> number of songs
        return len(self.songs)

    def __add__(self, other):           # playlist + playlist -> merged playlist
        return Playlist(f'{self.name} + {other.name}', self.songs + other.songs)

    def __str__(self):
        return f'{self.name} ({len(self)} songs)'


print('\n' + '=' * 20, '7. Operator overloading', '=' * 20)
salary = Money(80000)
bonus = Money(15000)
print(salary + bonus)                   # Rs. 95000
print(salary > bonus)                   # True
print(Money(500) == Money(500))         # True  (without __eq__ this would be False!)

study = Playlist('Study', ['Lofi 1', 'Lofi 2', 'Rain'])
gym = Playlist('Gym', ['Power', 'Run'])
print(len(study))                       # 3
print(study + gym)                      # Study + Gym (5 songs)


# ==============================================================
# 8. FORCING CHILDREN TO WRITE A METHOD (NotImplementedError)
# ==============================================================
# In section 3, Shape.area() returned 0, which is a silent, wrong answer.
# A better way: the parent says "every child MUST write this method".
# If a child forgets, Python raises an error instead of giving a wrong result.

class Payment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        raise NotImplementedError('Every payment type must write its own pay()')

    def receipt(self):
        print(f'Paid Rs. {self.amount} -> {self.pay()}')


class Cash(Payment):
    def pay(self):
        return 'counted the notes 💵'


class Card(Payment):
    def __init__(self, amount, last_digits):
        super().__init__(amount)
        self.last_digits = last_digits

    def pay(self):
        return f'charged card ending in {self.last_digits} 💳'


class Wallet(Payment):
    def pay(self):
        return 'scanned the QR code 📱'


class Cheque(Payment):
    pass                                # forgot to write pay()!


print('\n' + '=' * 20, '8. NotImplementedError', '=' * 20)
for payment in [Cash(1500), Card(4200, '4242'), Wallet(800)]:
    payment.receipt()

try:
    Cheque(10000).receipt()
except NotImplementedError as error:
    print('Error:', error)

# Advanced (for later): Python's 'abc' module (from abc import ABC, abstractmethod)
# can stop you from even CREATING a Cheque object until pay() is written.
# This idea is called ABSTRACTION.


# ==============================================================
# 9. EXAMPLE: TOOLS FOR AN AI AGENT 🤖
# ==============================================================
# This is where polymorphism meets our course! An AI agent has a box
# of TOOLS. Every tool has the SAME methods: name and run(text).
# The agent doesn't need to know how each tool works inside. It just
# picks a tool and calls run(). Adding a new tool = writing one new class.

class Tool:
    name = 'tool'

    def run(self, text):
        raise NotImplementedError


class Calculator(Tool):
    name = 'calculator'

    def run(self, text):
        a, op, b = text.split()         # e.g. '12 * 4'
        a, b = float(a), float(b)
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            return a / b if b != 0 else 'Cannot divide by zero'
        return f'Unknown operator {op}'


class WordCounter(Tool):
    name = 'word_counter'

    def run(self, text):
        return f'{len(text.split())} words'


class Shouter(Tool):
    name = 'shouter'

    def run(self, text):
        return text.upper() + '!!!'


class SimpleAgent:
    def __init__(self, tools):
        # store the tools in a dictionary: {'calculator': Calculator(), ...}
        self.tools = {tool.name: tool for tool in tools}

    def handle(self, tool_name, text):
        tool = self.tools.get(tool_name)
        if tool is None:
            return f"Sorry, I don't have a tool called '{tool_name}'"
        return tool.run(text)           # <- POLYMORPHISM: same call, any tool


print('\n' + '=' * 20, '9. AI agent tools', '=' * 20)
agent = SimpleAgent([Calculator(), WordCounter(), Shouter()])
print(agent.handle('calculator', '12 * 4'))
print(agent.handle('word_counter', 'Agentic AI is the future of software'))
print(agent.handle('shouter', 'polymorphism is awesome'))
print(agent.handle('translator', 'hello'))


# ==============================================================
# 10. METHOD OVERLOADING? (PYTHON'S WAY)
# ==============================================================
# In some languages (Java, C++) you can write the SAME method name
# many times with different parameters. In Python, the LAST one wins:
#
#     class Calc:
#         def add(self, a, b):        return a + b
#         def add(self, a, b, c):     return a + b + c   # replaces the first!
#
#     Calc().add(1, 2)   # TypeError: missing argument 'c'
#
# Python's way: use DEFAULT arguments or *args (from Class 10).

class Calc:
    def add(self, *numbers):            # works with any number of values
        return sum(numbers)


print('\n' + '=' * 20, '10. Overloading, Python style', '=' * 20)
calc = Calc()
print(calc.add(1, 2))                   # 3
print(calc.add(1, 2, 3, 4))             # 10


# ==============================================================
# 11. COMMON MISTAKES
# ==============================================================
#
# Mistake 1: Different method names in different classes
#
#     class Dog:  def speak(self): ...
#     class Cat:  def talk(self):  ...     # should also be speak()!
#
#     for pet in [Dog(), Cat()]:
#         pet.speak()     # AttributeError: 'Cat' object has no attribute 'speak'
#
#   Polymorphism only works when the method names are EXACTLY the same.
#
# Mistake 2: Different parameters in the overridden method
#
#     class Shape:  def area(self): ...
#     class Circle(Shape):  def area(self, radius): ...   # extra parameter!
#
#     for shape in shapes: shape.area()   # TypeError for Circle
#
#   Keep the SAME parameters, and store extra data in __init__ instead.
#
# Mistake 3: Checking the type instead of using polymorphism
#
#     if type(shape) == Circle: ...       # defeats the whole purpose
#
# Mistake 4: Overriding a method with the exact same code as the parent
#   (like the old Manager.describe()). If nothing changes, don't override:
#   just inherit it.

print('\n' + '=' * 20, '11. Common mistake demo', '=' * 20)


class Parrot:
    def talk(self):                     # should have been speak()
        return 'Hello!'


try:
    make_it_talk(Parrot())
except AttributeError as error:
    print('Error:', error)


# ==============================================================
# 12. EXERCISES FOR YOU
# ==============================================================
#
# Exercise 1 (easy):
#   Make classes Car, Bike and Boat (no inheritance), each with a
#   method move() that prints how it moves. Loop over a list of all
#   three and call move().
#
# Exercise 2 (easy):
#   Make a parent class Animal with sound(). Make Cow, Goat and Lion
#   override it. Write ONE function animal_concert(animals) that
#   prints every animal's sound.
#
# Exercise 3 (medium):
#   Add a Triangle(base, height) class to the Shape example in
#   section 3. Don't change the loop at all. It should just work!
#
# Exercise 4 (medium) - operator overloading:
#   Make a class Point(x, y). Add __add__ (adds x's and y's),
#   __eq__ and __str__ so that:
#       print(Point(1, 2) + Point(3, 4))   ->  Point(4, 6)
#       print(Point(1, 2) == Point(1, 2))  ->  True
#
# Exercise 5 (challenge) - notifications:
#   Make a parent Notification(message) with send() that raises
#   NotImplementedError. Make EmailNotification, SMSNotification and
#   WhatsAppNotification. Each send() prints the message in its own
#   format. Send one message through all three in a loop.
#
# Exercise 6 (challenge) - grow the AI agent:
#   Add 2 new tools to the agent in section 9:
#     - Reverser: returns the text reversed
#     - VowelCounter: returns how many vowels are in the text
#   Then let the user type the tool name and text with input(),
#   in a loop that stops when they type 'quit'.

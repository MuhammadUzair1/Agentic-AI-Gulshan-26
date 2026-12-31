"""
================================================================
 Module 1 - Python Advanced | Class 17: Encapsulation
================================================================

ENCAPSULATION = wrapping DATA and the METHODS that use it inside a
                class (a "capsule"), and CONTROLLING who can change
                that data and how.

Real-life example: an ATM machine.
    The money is INSIDE the machine. You can't open it and grab cash.
    You can only use the BUTTONS it gives you:
        check balance, withdraw, deposit
    And every button has RULES:
        - you can't withdraw more than your balance
        - you need the correct PIN
    The data (money) is HIDDEN, and you can reach it only through
    SAFE methods that check the rules.

Another one: a medicine capsule 💊
    The medicine is inside. You don't touch it directly.
    The capsule protects it and delivers it the right way.

In Python:
    - Keep important data PRIVATE         self.__balance
    - Give SAFE methods to use it         deposit(), withdraw(), get_balance()
    - Those methods CHECK the rules       amount must be positive, etc.

Why is this useful?
    - Stops bugs: nobody can accidentally set age = -5 or balance = -1000000
    - Keeps the rules in ONE place (inside the class)
    - You can change how the class works inside without breaking
      the code that uses it

Topics covered in this file:
    1. The problem: anyone can change anything
    2. Access levels: public, _protected, __private
    3. Private attributes are not REALLY private (name mangling)
    4. Getters and setters
    5. Private methods
    6. @property - the Pythonic getter and setter
    7. Read-only properties
    8. Example: bank account
    9. Example: student marks
   10. The 4 pillars of OOP
   11. Common mistakes
   12. Exercises for you

Suggested plan for a 90-minute class:
    00-10 min : Section 1        (why we need encapsulation)
    10-30 min : Sections 2-3     (public / protected / private)  <- MAIN TOPIC
    30-45 min : Sections 4-5     (getters, setters, private methods)
    45-60 min : Sections 6-7     (@property, read-only)
    60-80 min : Sections 8-9     (practice examples - build them live)
    80-90 min : Sections 10-12   (4 pillars, mistakes, exercises / Q&A)
"""


# ==============================================================
# 1. THE PROBLEM: ANYONE CAN CHANGE ANYTHING
# ==============================================================
# With normal (public) attributes, any code can put ANY value in them,
# even values that make no sense.

class OpenAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance


print('=' * 20, '1. The problem', '=' * 20)
acc = OpenAccount('Ali', 5000)
acc.balance = -1000000          # no error! The data is now WRONG.
print(acc.owner, 'has balance', acc.balance)

# Nothing stopped this. In a real bank app that would be a disaster.
# Encapsulation fixes it: hide the data, and change it only through
# methods that CHECK the rules.


# ==============================================================
# 2. ACCESS LEVELS: public, _protected, __private
# ==============================================================
#
#   | Name style  | Called      | Meaning                                      |
#   |-------------|-------------|----------------------------------------------|
#   | name        | public      | Anyone can read and change it                |
#   | _name       | protected   | "Please don't touch from outside" (a hint)   |
#   | __name      | private     | Hidden: can't be used directly from outside  |
#
# Note: _protected is only a CONVENTION (a polite sign). Python does
# NOT stop you from using it. __private is actually hidden by Python.

class Person:
    def __init__(self, name, age, gender):
        self.name = name                # public
        self._gender = gender           # protected (a hint)
        self.__age = age                # private

    def describe(self):
        # INSIDE the class, private attributes work normally
        print(f'{self.name} is {self.__age} years old')

    def get_age(self):
        return self.__age


print('\n' + '=' * 20, '2. Access levels', '=' * 20)
p = Person('Uzair', 25, 'Male')
print(p.name)               # public    -> works
print(p._gender)            # protected -> works (but you SHOULDN'T do this)
print(p.get_age())          # private   -> read it through a method
p.describe()

try:
    print(p.__age)          # private   -> can't be used from outside
except AttributeError as error:
    print('Error:', error)


# ==============================================================
# 3. PRIVATE ATTRIBUTES ARE NOT *REALLY* PRIVATE
# ==============================================================
# Python hides __age by secretly RENAMING it to _Person__age.
# This is called NAME MANGLING.

print('\n' + '=' * 20, '3. Name mangling', '=' * 20)
print(p.__dict__)           # shows every attribute and its real name
print(p._Person__age)       # 25 -> it IS possible, but NEVER do this

# So why use __private at all?
#   - It stops ACCIDENTAL changes (the most common kind of bug)
#   - It clearly tells other programmers: "don't touch this"
# Python's motto: "We are all consenting adults here."

# ⚠️ Watch out: assigning p.__age from OUTSIDE does not change the private
# attribute. It creates a brand-new, separate public attribute:
p.__age = 99
print(p.get_age())          # still 25!
print(p.__dict__)           # now has BOTH '_Person__age': 25 and '__age': 99


# ==============================================================
# 4. GETTERS AND SETTERS
# ==============================================================
# GETTER = a method that READS a private attribute       get_sides()
# SETTER = a method that CHANGES it, but CHECKS first     set_sides()
#
# The setter is where we put the RULES.

class Shape:
    def __init__(self, name, sides):
        self.name = name
        self.__sides = 0
        self.set_sides(sides)           # use the setter here too, so the rule
                                        # also applies when creating the object

    # getter
    def get_sides(self):
        return self.__sides

    # setter
    def set_sides(self, sides):
        if sides < 3:                   # a closed shape needs at least 3 sides
            print(f"Error: a shape can't have {sides} side(s). Value not changed.")
        else:
            self.__sides = sides


print('\n' + '=' * 20, '4. Getters and setters', '=' * 20)
s = Shape('Triangle', 3)
print(s.name, 'has', s.get_sides(), 'sides')

s.set_sides(2)                          # rejected by the rule
print(s.name, 'has', s.get_sides(), 'sides')    # still 3

s.set_sides(4)                          # allowed
s.name = 'Square'
print(s.name, 'has', s.get_sides(), 'sides')


# ==============================================================
# 5. PRIVATE METHODS
# ==============================================================
# Methods can be private too: def __method(self).
# Use them for "helper" work that only the class itself needs.
# Outside code should not (and cannot easily) call them.

class Vehicle:
    def __init__(self, model, brand, doors):
        self.model = model
        self.brand = brand
        self.__validate_doors(doors)    # check BEFORE saving
        self.__doors = doors

    def __validate_doors(self, doors):  # private helper method
        if doors < 2:
            raise ValueError('No car has fewer than 2 doors')

    def describe(self):
        print(f'This {self.brand} car (model {self.model}) has {self.__doors} doors')


print('\n' + '=' * 20, '5. Private methods', '=' * 20)
v = Vehicle(2020, 'Audi', 4)
v.describe()

try:
    Vehicle(2022, 'Toyota', 1)          # the private method rejects this
except ValueError as error:
    print('Error:', error)

# v.__validate_doors(1)  -> AttributeError: can't call it from outside


# ==============================================================
# 6. @property - THE PYTHONIC GETTER AND SETTER
# ==============================================================
# get_age() / set_age() work, but writing obj.get_age() everywhere is
# long. With @property we get the SAME protection, and the code still
# looks like a normal attribute:
#
#     student.age          -> runs the GETTER  (@property)
#     student.age = 20     -> runs the SETTER  (@age.setter)

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age                  # this already goes through the setter!

    @property
    def age(self):                      # GETTER
        return self.__age

    @age.setter
    def age(self, value):               # SETTER (with rules)
        if not isinstance(value, int):
            raise TypeError('Age must be a whole number')
        if value < 5 or value > 100:
            raise ValueError('Age must be between 5 and 100')
        self.__age = value


print('\n' + '=' * 20, '6. @property', '=' * 20)
st = Student('Sara', 20)
print(st.name, 'is', st.age)            # looks like an attribute, uses the getter
st.age = 21                             # looks like an assignment, uses the setter
print(st.name, 'is now', st.age)

for bad_age in [-3, 'twenty']:
    try:
        st.age = bad_age
    except (ValueError, TypeError) as error:
        print(f'Error for {bad_age!r}: {error}')

# getter/setter methods vs @property:
#   s.get_sides()         vs   st.age
#   s.set_sides(4)        vs   st.age = 21
# Both protect the data. @property is the style most Python code uses.


# ==============================================================
# 7. READ-ONLY PROPERTIES
# ==============================================================
# A @property WITHOUT a setter can be read, but never changed.
# Great for values that are CALCULATED from other data.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):                     # calculated every time it's read
        return self.length * self.width


print('\n' + '=' * 20, '7. Read-only property', '=' * 20)
r = Rectangle(4, 5)
print('Area:', r.area)                  # 20 (no brackets!)
r.length = 10
print('Area after change:', r.area)     # 50, always up to date

try:
    r.area = 999                        # no setter, so this is not allowed
except AttributeError as error:
    print('Error:', error)


# ==============================================================
# 8. EXAMPLE: BANK ACCOUNT
# ==============================================================
# The balance is PRIVATE. The ONLY ways to change it are deposit()
# and withdraw(), and both check the rules. The balance can be READ
# (read-only property), but nobody can set it directly.

class BankAccount:
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.__pin = pin
        self.__balance = balance
        self.__history = []             # private list of transactions

    @property
    def balance(self):                  # read-only
        return self.__balance

    def __check_pin(self, pin):         # private helper
        return pin == self.__pin

    def deposit(self, amount):
        if amount <= 0:
            print('Deposit amount must be positive')
            return
        self.__balance += amount
        self.__history.append(f'+{amount}')
        print(f'Deposited Rs. {amount}. Balance: Rs. {self.__balance}')

    def withdraw(self, amount, pin):
        if not self.__check_pin(pin):
            print('Wrong PIN ❌')
        elif amount <= 0:
            print('Withdraw amount must be positive')
        elif amount > self.__balance:
            print(f'Not enough balance. You have Rs. {self.__balance}')
        else:
            self.__balance -= amount
            self.__history.append(f'-{amount}')
            print(f'Withdrew Rs. {amount}. Balance: Rs. {self.__balance}')

    def statement(self):
        print(f'{self.owner}: {", ".join(self.__history)} | Balance: Rs. {self.__balance}')


print('\n' + '=' * 20, '8. Bank account', '=' * 20)
account = BankAccount('Ayesha', pin=1234, balance=5000)
account.deposit(2000)
account.deposit(-500)                   # rejected
account.withdraw(1000, pin=1111)        # wrong PIN
account.withdraw(50000, pin=1234)       # not enough balance
account.withdraw(1500, pin=1234)        # works
account.statement()
print('Balance:', account.balance)

try:
    account.balance = 1000000           # can't cheat! There's no setter
except AttributeError as error:
    print('Error:', error)


# ==============================================================
# 9. EXAMPLE: STUDENT MARKS
# ==============================================================
# Marks must always stay between 0 and 100. The grade is CALCULATED
# from the marks (read-only), so it can never be out of sync.

class ReportCard:
    def __init__(self, name):
        self.name = name
        self.__marks = {}               # private: {'Maths': 90, ...}

    def add_mark(self, subject, mark):
        if not 0 <= mark <= 100:
            print(f'Invalid mark {mark} for {subject} (must be 0-100)')
            return
        self.__marks[subject] = mark

    @property
    def average(self):
        if len(self.__marks) == 0:
            return 0
        return sum(self.__marks.values()) / len(self.__marks)

    @property
    def grade(self):
        avg = self.average
        if avg >= 80:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 60:
            return 'C'
        elif avg >= 50:
            return 'D'
        return 'F'


print('\n' + '=' * 20, '9. Student marks', '=' * 20)
card = ReportCard('Hamza')
card.add_mark('Maths', 92)
card.add_mark('English', 78)
card.add_mark('Urdu', 150)              # rejected
card.add_mark('Python', 88)
print(f'{card.name}: average {round(card.average, 2)}, grade {card.grade}')


# ==============================================================
# 10. THE 4 PILLARS OF OOP 🏛️
# ==============================================================
# You have now learned the main ideas of Object Oriented Programming:
#
#   | Pillar          | One-line meaning                              | Class |
#   |-----------------|-----------------------------------------------|-------|
#   | Encapsulation   | Hide data, allow access only via safe methods | 17    |
#   | Inheritance     | Child classes REUSE a parent's code           | 15    |
#   | Polymorphism    | Same method name, different behaviour         | 16    |
#   | Abstraction     | Show WHAT something does, hide HOW it does it | 16-17 |
#
# Abstraction in one example: you call account.withdraw(1500, pin=1234).
# You don't need to know HOW the PIN is checked or WHERE the history is
# stored. You just use the simple button the class gives you.


# ==============================================================
# 11. COMMON MISTAKES
# ==============================================================
#
# Mistake 1: Thinking _protected is hidden
#     p._gender works fine from outside. The single underscore is only a hint.
#
# Mistake 2: "Setting" a private attribute from outside
#     p.__age = 99   # creates a NEW attribute; the real one is unchanged
#                    # (see the end of section 3)
#
# Mistake 3: A setter that doesn't actually check anything
#     def set_age(self, value):
#         self.__age = value       # no rule, so why have a setter at all?
#
# Mistake 4: Using the same name for the property and the private data
#     @property
#     def age(self):
#         return self.age          # calls itself forever -> RecursionError!
#     Use self.__age (or self._age) for the stored value.
#
# Mistake 5: Calling a property with brackets
#     r.area()       # TypeError: 'int' object is not callable
#     r.area         # correct

print('\n' + '=' * 20, '11. Common mistake demo', '=' * 20)
try:
    r.area()                            # property used like a method
except TypeError as error:
    print('Error:', error)


# ==============================================================
# 12. EXERCISES FOR YOU
# ==============================================================
#
# Exercise 1 (easy):
#   Make a class Mobile with a private __battery (0-100).
#   Add get_battery() and charge(amount), so the battery never goes above 100.
#
# Exercise 2 (easy):
#   Make a class Temperature with a private __celsius and a @property
#   'fahrenheit' (read-only) that returns celsius * 9 / 5 + 32.
#
# Exercise 3 (medium):
#   Make a class Product(name, price, stock). Use @property setters so
#   price can never be negative and stock can never go below 0.
#   Add a method sell(quantity) that reduces the stock only if enough is left.
#
# Exercise 4 (medium):
#   Make a class User(username, password) with a private __password.
#   Add check_password(text) that returns True/False, and
#   change_password(old, new) that only works if 'old' is correct
#   and 'new' is at least 8 characters long.
#
# Exercise 5 (challenge) - combine all 4 pillars:
#   Make a parent class Account with a private __balance and a
#   read-only balance property. Make SavingsAccount and CurrentAccount
#   children that override withdraw() with different rules
#   (savings: no overdraft; current: overdraft up to Rs. 5000).
#   Put both in a list and call withdraw() on each in a loop.
#   (Hint: children can't use the parent's __balance directly. Use a
#    protected _balance, or ask the parent through super().)

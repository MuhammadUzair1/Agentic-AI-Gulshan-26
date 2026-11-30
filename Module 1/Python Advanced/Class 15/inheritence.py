"""
================================================================
 Module 1 - Python Advanced | Class 15: Inheritance
================================================================

INHERITANCE = a class can REUSE the code of another class.

In real life you inherit things from your parents: eye colour,
surname, maybe the family house. You did not build them yourself,
you simply GOT them - and you can still have your OWN things too.

Classes work the same way:

    PARENT class (also called BASE class / SUPER class)
        -> the class that GIVES its attributes and methods

    CHILD class (also called DERIVED class / SUB class)
        -> the class that RECEIVES them, and can add its own

    Syntax:
        class Child(Parent):
            ...

Real-life example: a school system.
    Every Person has a first name, last name and age.
    A Student IS A Person      + has a grade
    A Teacher IS A Person      + has a subject
    So we write the common part ONCE (Person) and let Student
    and Teacher inherit it.

    Golden rule: use inheritance when you can say "Child IS A Parent".
        Student IS A Person      -> OK, inherit
        Car IS A Vehicle         -> OK, inherit
        Car IS A Engine          -> WRONG (a car HAS an engine)

Topics covered in this file:
    1. The problem: repeating code
    2. Your first parent and child class
    3. Child class with its OWN attributes -> super().__init__()
    4. Child class with its OWN methods
    5. Method overriding (child changes a parent method)
    6. Extending a parent method with super()
    7. Types of inheritance
         7a. Single
         7b. Multilevel   (grandparent -> parent -> child)
         7c. Hierarchical (one parent, many children)
         7d. Multiple     (one child, many parents)
    8. MRO - who does Python ask first?
    9. isinstance() and issubclass()
   10. Practice examples
   11. Common mistakes
   12. Exercises for you

Suggested plan for a 90-minute class:
    00-10 min : Section 1        (why inheritance)
    10-35 min : Sections 2-4     (parent/child, super())  <- MAIN TOPIC
    35-50 min : Sections 5-6     (overriding, extending)
    50-65 min : Sections 7-8     (types of inheritance, MRO)
    65-70 min : Section 9        (isinstance / issubclass)
    70-85 min : Section 10       (practice examples - build them live)
    85-90 min : Sections 11-12   (mistakes, exercises / Q&A)
"""


# ==============================================================
# 1. THE PROBLEM: REPEATING CODE
# ==============================================================
# Without inheritance, Student and Teacher both need a name and age,
# so we end up writing the SAME code twice:

class StudentNoInheritance:
    def __init__(self, fname, lname, age, grade):
        self.firstname = fname      # repeated
        self.lastname = lname       # repeated
        self.age = age              # repeated
        self.grade = grade

    def printname(self):            # repeated
        print(f'Full name is {self.firstname} {self.lastname}')


class TeacherNoInheritance:
    def __init__(self, fname, lname, age, subject):
        self.firstname = fname      # repeated
        self.lastname = lname       # repeated
        self.age = age              # repeated
        self.subject = subject

    def printname(self):            # repeated
        print(f'Full name is {self.firstname} {self.lastname}')

# Problem: if we want to change printname(), we must change it in
# EVERY class. With 10 classes that is 10 changes (and 10 chances
# to make a mistake). Inheritance fixes this.

print('=' * 20, '1. The problem', '=' * 20)
StudentNoInheritance('Ali', 'Raza', 20, 'A').printname()
TeacherNoInheritance('Sana', 'Malik', 35, 'Maths').printname()


# ==============================================================
# 2. YOUR FIRST PARENT AND CHILD CLASS
# ==============================================================
# The simplest child class adds NOTHING - it just inherits everything.

class Person:                                   # PARENT class
    def __init__(self, fname, lname, age):
        self.firstname = fname
        self.lastname = lname
        self.age = age

    def printname(self):
        print(f'Full name is {self.firstname} {self.lastname}')

    def introduce(self):
        print(f'Hi, I am {self.firstname} and I am {self.age} years old.')


class Guest(Person):                            # CHILD class
    pass    # 'pass' = "nothing extra". Guest gets EVERYTHING from Person.


print('\n' + '=' * 20, '2. First parent & child', '=' * 20)
g = Guest('Bilal', 'Ahmed', 30)     # uses Person's __init__ automatically
g.printname()                       # method from Person
g.introduce()                       # method from Person
print('Guest age:', g.age)          # attribute from Person

# We never wrote __init__, printname or introduce inside Guest,
# but they all work - that is inheritance!


# ==============================================================
# 3. CHILD CLASS WITH ITS OWN ATTRIBUTES -> super().__init__()
# ==============================================================
# A Student needs everything a Person has, PLUS a grade.
# If the child writes its OWN __init__, the parent's __init__ is
# NOT called automatically. So we call it ourselves using super().
#
#     super()  = "my parent class"
#     super().__init__(...)  = "run my parent's constructor"
#
# Think of it like this:
#     Parent sets up : firstname, lastname, age
#     Child sets up  : grade (only the NEW thing)

class Student(Person):
    def __init__(self, fname, lname, age, grade):
        super().__init__(fname, lname, age)     # let Person handle these 3
        self.grade = grade                      # Student handles only this

    def grading(self):
        print(f'Grade of student {self.firstname} is {self.grade}')


print('\n' + '=' * 20, '3. super().__init__()', '=' * 20)
a = Student('Uzair', 'Khan', 24, 'A')
a.printname()       # from Person
a.introduce()       # from Person
a.grading()         # from Student

# Note: you can also write  Person.__init__(self, fname, lname, age)
# It does the same job, but super() is preferred because you do not
# have to type the parent's name (and you must not forget 'self').


# ==============================================================
# 4. CHILD CLASS WITH ITS OWN METHODS
# ==============================================================
# A child can add as many new methods as it wants.
# The PARENT cannot use the child's methods - inheritance only goes DOWN.

class Teacher(Person):
    def __init__(self, fname, lname, age, subject):
        super().__init__(fname, lname, age)
        self.subject = subject

    def teach(self):
        print(f'{self.firstname} is teaching {self.subject}.')

    def check_paper(self, student):
        print(f'{self.firstname} checked the paper of {student.firstname}.')


print('\n' + '=' * 20, '4. Child\'s own methods', '=' * 20)
t = Teacher('Sana', 'Malik', 35, 'Python')
t.printname()           # from Person
t.teach()               # from Teacher
t.check_paper(a)        # a Teacher can work with a Student object

p = Person('Hamza', 'Ali', 40)
# p.teach()             # ERROR! A Person is not a Teacher.
                        # AttributeError: 'Person' object has no attribute 'teach'


# ==============================================================
# 5. METHOD OVERRIDING (CHILD CHANGES A PARENT METHOD)
# ==============================================================
# If the child writes a method with the SAME NAME as the parent,
# the child's version is used. This is called OVERRIDING.
#
# Python searches for a method like this:
#     1. look in the object's own class (child)  -> found? use it
#     2. not found? look in the parent class      -> found? use it
#     3. still not found? -> AttributeError

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f'{self.name} makes a sound.')

    def sleep(self):
        print(f'{self.name} is sleeping... Zzz')


class Dog(Animal):
    def speak(self):                            # overrides Animal.speak
        print(f'{self.name} says: Woof Woof!')


class Cat(Animal):
    def speak(self):                            # overrides Animal.speak
        print(f'{self.name} says: Meow!')


class Fish(Animal):
    pass                                        # does NOT override


print('\n' + '=' * 20, '5. Method overriding', '=' * 20)
Dog('Tommy').speak()        # Dog's version
Cat('Kitty').speak()        # Cat's version
Fish('Nemo').speak()        # no speak() in Fish -> uses Animal's version
Dog('Tommy').sleep()        # sleep() not overridden -> Animal's version

# Same method name, different behaviour for each class.
# This idea is called POLYMORPHISM ("many forms"):
pets = [Dog('Tommy'), Cat('Kitty'), Fish('Nemo')]
for pet in pets:
    pet.speak()             # we don't care WHICH animal it is


# ==============================================================
# 6. EXTENDING A PARENT METHOD WITH super()
# ==============================================================
# Overriding REPLACES the parent's method completely.
# Sometimes we want to KEEP the parent's work and ADD a little extra.
# Then we call super().method_name() inside the child's method.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f'Name   : {self.name}')
        print(f'Salary : Rs. {self.salary}')


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def show_details(self):
        super().show_details()                  # 1. do what the parent does
        print(f'Team   : {self.team_size} people')   # 2. then add the extra


print('\n' + '=' * 20, '6. Extending with super()', '=' * 20)
e = Employee('Ahmed', 80000)
m = Manager('Fatima', 200000, 8)
e.show_details()
print('-' * 25)
m.show_details()


# ==============================================================
# 7. TYPES OF INHERITANCE
# ==============================================================
#
#   7a. SINGLE          7b. MULTILEVEL       7c. HIERARCHICAL        7d. MULTIPLE
#
#     Parent             Grandparent              Parent           Parent1   Parent2
#       |                    |                  /    |    \            \       /
#     Child               Parent           Child1 Child2 Child3          Child
#                            |
#                          Child
#
# 7a. SINGLE: one parent, one child.
#     We already did this:  Student(Person), Dog(Animal), Manager(Employee)


# --------------------------------------------------------------
# 7b. MULTILEVEL: Grandparent -> Parent -> Child
# --------------------------------------------------------------
# The child gets EVERYTHING from the parent AND the grandparent.

class Vehicle:                                  # grandparent
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f'{self.brand} engine started.')


class Car(Vehicle):                             # parent
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors

    def drive(self):
        print(f'{self.brand} car with {self.doors} doors is driving.')


class ElectricCar(Car):                         # child
    def __init__(self, brand, doors, battery):
        super().__init__(brand, doors)
        self.battery = battery

    def charge(self):
        print(f'{self.brand} is charging its {self.battery} kWh battery.')


print('\n' + '=' * 20, '7b. Multilevel', '=' * 20)
tesla = ElectricCar('Tesla', 4, 75)
tesla.start()       # from Vehicle (grandparent)
tesla.drive()       # from Car (parent)
tesla.charge()      # from ElectricCar (itself)


# --------------------------------------------------------------
# 7c. HIERARCHICAL: one parent, many children
# --------------------------------------------------------------
# Person -> Student, Teacher, Guest  (already built above!)
# All three share Person's code, but each adds its own things.

print('\n' + '=' * 20, '7c. Hierarchical', '=' * 20)
for someone in [a, t, g]:
    someone.introduce()         # all of them got introduce() from Person


# --------------------------------------------------------------
# 7d. MULTIPLE: one child, many parents
# --------------------------------------------------------------
# An Athlete IS A Person and also HAS an Address.
# We inherit from BOTH by listing them with a comma.

class Address:                                  # second parent
    def __init__(self, city, country):
        self.city = city
        self.country = country

    def show_address(self):
        print(f'Address: {self.city}, {self.country}')


class Athlete(Person, Address):                 # TWO parents
    def __init__(self, fname, lname, age, city, country, sport):
        # With two parents, the simplest way is to call each
        # parent's __init__ BY NAME (and pass 'self' yourself).
        Person.__init__(self, fname, lname, age)
        Address.__init__(self, city, country)
        self.sport = sport

    def play(self):
        print(f'{self.firstname} plays {self.sport}.')


print('\n' + '=' * 20, '7d. Multiple', '=' * 20)
b = Athlete('Hasnain', 'Shah', 22, 'Thar', 'Pakistan', 'Cricket')
b.printname()           # from Person
b.show_address()        # from Address
b.play()                # from Athlete


# ==============================================================
# 8. MRO - WHO DOES PYTHON ASK FIRST?
# ==============================================================
# MRO = Method Resolution Order.
# When both parents have a method with the SAME name, which one wins?
# Python checks from LEFT to RIGHT in the class definition.

class Father:
    def skills(self):
        print('Gardening (from Father)')


class Mother:
    def skills(self):
        print('Cooking (from Mother)')


class Child1(Father, Mother):       # Father written first
    pass


class Child2(Mother, Father):       # Mother written first
    pass


print('\n' + '=' * 20, '8. MRO', '=' * 20)
Child1().skills()       # Gardening -> Father is first
Child2().skills()       # Cooking   -> Mother is first

# You can see the search order yourself:
print([cls.__name__ for cls in Child1.__mro__])
# ['Child1', 'Father', 'Mother', 'object']
#
# 'object' is at the end because EVERY class in Python secretly
# inherits from 'object'. That is where things like __str__ and
# __init__ come from when you don't write them.


# ==============================================================
# 10. PRACTICE EXAMPLES
# ==============================================================

# --------------------------------------------------------------
# Example 1: Bank Accounts
# --------------------------------------------------------------
# All accounts can deposit and withdraw.
# A SavingsAccount also earns interest.
# A CurrentAccount allows a small overdraft (balance can go below 0).

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f'{self.owner} deposited Rs. {amount}. Balance: Rs. {self.balance}')

    def withdraw(self, amount):
        if amount > self.balance:
            print(f'Sorry {self.owner}, not enough balance!')
        else:
            self.balance -= amount
            print(f'{self.owner} withdrew Rs. {amount}. Balance: Rs. {self.balance}')


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f'Interest added: Rs. {interest}. Balance: Rs. {self.balance}')


class CurrentAccount(BankAccount):
    def __init__(self, owner, balance=0, overdraft_limit=5000):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):                 # OVERRIDE: different rule
        if amount > self.balance + self.overdraft_limit:
            print(f'Sorry {self.owner}, overdraft limit crossed!')
        else:
            self.balance -= amount
            print(f'{self.owner} withdrew Rs. {amount}. Balance: Rs. {self.balance}')


print('\n' + '=' * 20, '10.1 Bank Accounts', '=' * 20)
s = SavingsAccount('Ayesha', 10000)
s.deposit(5000)
s.add_interest()
s.withdraw(50000)               # not allowed

c = CurrentAccount('Usman', 2000)
c.withdraw(6000)                # allowed - goes to -4000 (overdraft)
c.withdraw(5000)                # not allowed - limit crossed


# --------------------------------------------------------------
# Example 2: Shapes (overriding + polymorphism)
# --------------------------------------------------------------

class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def describe(self):
        # describe() is written ONCE in the parent, but it calls
        # self.area() - which runs the CHILD's version!
        print(f'{self.name} has area {round(self.area(), 2)}')


class Rectangle(Shape):
    def __init__(self, length, width):
        super().__init__('Rectangle')
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        super().__init__('Circle')
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


class Square(Rectangle):                        # a Square IS A Rectangle
    def __init__(self, side):
        super().__init__(side, side)
        self.name = 'Square'


print('\n' + '=' * 20, '10.2 Shapes', '=' * 20)
shapes = [Rectangle(4, 5), Circle(3), Square(6)]
for shape in shapes:
    shape.describe()

total = sum(shape.area() for shape in shapes)
print('Total area of all shapes:', round(total, 2))


# --------------------------------------------------------------
# Example 3: Online Store Products
# --------------------------------------------------------------

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def final_price(self):
        return self.price

    def __str__(self):
        return f'{self.name:<12} Rs. {self.final_price()}'


class DiscountedProduct(Product):
    def __init__(self, name, price, discount_percent):
        super().__init__(name, price)
        self.discount_percent = discount_percent

    def final_price(self):
        return self.price - (self.price * self.discount_percent / 100)


class ImportedProduct(Product):
    def __init__(self, name, price, tax_percent=17):
        super().__init__(name, price)
        self.tax_percent = tax_percent

    def final_price(self):
        return self.price + (self.price * self.tax_percent / 100)


print('\n' + '=' * 20, '10.3 Online Store', '=' * 20)
cart = [
    Product('Notebook', 200),
    DiscountedProduct('Shoes', 5000, 20),
    ImportedProduct('Headphones', 10000),
]
for item in cart:
    print(item)         # __str__ is inherited, final_price() is overridden

print('Cart total: Rs.', sum(item.final_price() for item in cart))


# ==============================================================
# 11. COMMON MISTAKES
# ==============================================================
#
# Mistake 1: Forgetting to call the parent's __init__
#
#     class Student(Person):
#         def __init__(self, fname, lname, age, grade):
#             self.grade = grade             # forgot super().__init__ !
#
#     s = Student('Ali', 'Khan', 20, 'A')
#     s.printname()   # AttributeError: no attribute 'firstname'
#
# Mistake 2: Forgetting 'self' when calling the parent by name
#
#     Person.__init__(fname, lname, age)         # WRONG
#     Person.__init__(self, fname, lname, age)   # RIGHT
#     super().__init__(fname, lname, age)        # RIGHT (no self with super)
#
# Mistake 3: Passing the wrong number of arguments to the parent
#
#     super().__init__(fname, lname)   # TypeError: missing 'age'
#
# Mistake 4: Using inheritance when it is not an "IS A" relationship
#
#     class Engine: ...
#     class Car(Engine): ...    # WRONG - a car is not an engine,
#                               # a car HAS an engine.

print('\n' + '=' * 20, '11. Common mistake demo', '=' * 20)


class BrokenStudent(Person):
    def __init__(self, fname, lname, age, grade):
        self.grade = grade              # forgot super().__init__()


try:
    BrokenStudent('Ali', 'Khan', 20, 'A').printname()
except AttributeError as error:
    print('Error:', error)


# ==============================================================
# 12. EXERCISES FOR YOU
# ==============================================================
#
# Exercise 1 (easy):
#   Make a class Vehicle with attributes brand and wheels, and a
#   method info(). Make two children: Bike (wheels = 2) and
#   Truck (adds load_capacity). Create one object of each and call info().
#
# Exercise 2 (easy):
#   Make a class Animal with a method speak(). Make Cow, Goat and
#   Lion that override speak(). Put them in a list and call speak()
#   in a loop.
#
# Exercise 3 (medium):
#   Make Employee(name, salary) with a method yearly_salary().
#   Make Developer(Employee) that adds 'language' and a bonus of
#   10% to yearly_salary() using super().
#
# Exercise 4 (medium) - multilevel:
#   Grandparent: LivingThing  -> method breathe()
#   Parent:      Human        -> method talk()
#   Child:       Programmer   -> method code()
#   Create a Programmer and call all three methods.
#
# Exercise 5 (challenge) - multiple inheritance:
#   Make class Flyer with fly() and class Swimmer with swim().
#   Make class Duck(Flyer, Swimmer) that can do both.
#   Then give BOTH Flyer and Swimmer a method move(), and predict
#   which one Duck().move() will call. Check your answer with Duck.__mro__.
#
# Exercise 6 (challenge) - mini school system:
#   Using Person, Student and Teacher from this file:
#     - give Student a list of marks and a method average()
#     - give Teacher a method give_marks(student, mark)
#     - create 1 teacher and 3 students, give marks, and print
#       each student's name with their average.

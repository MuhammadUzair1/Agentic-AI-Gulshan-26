# 🚀 Python Advanced: Object Oriented Programming (OOP)

Welcome to **Python Advanced**! In Python Basics you learned to store data in variables, lists and dictionaries, and to write functions that work on that data. Now you'll learn to **combine data and functions into objects**. This is how real-world software is built, including the AI agents we'll create later in this course. 🤖

---

## ✅ Before You Start

Make sure you are comfortable with:

- [ ] Variables, data types, lists and dictionaries *(Classes 2–7)*
- [ ] `if` / `elif` / `else` and loops *(Classes 8–9)*
- [ ] Functions, `*args`, `**kwargs` and default arguments *(Classes 10–11)*
- [ ] `try` / `except` *(Class 12)*

> 🛠️ Need to set up Python, VS Code or Jupyter? Follow the **[Python Basic Setup Guide](../Python%20Basic/README.md)**.

---

## 🧠 What Is OOP? (in one minute)

| Word | Meaning | Real-life example |
|---|---|---|
| **Class** | A **blueprint** or template | The design of a car |
| **Object** | A real thing made from the class | *Your* Honda Civic, *my* Corolla |
| **Attribute** | Data an object **has** | colour, model, speed |
| **Method** | A function an object **does** | `start()`, `brake()` |
| **`self`** | "This object", the one calling the method | "*my* car's speed" |

```python
class Car:                              # the blueprint
    def __init__(self, brand, color):   # runs when an object is created
        self.brand = brand              # attributes
        self.color = color

    def drive(self):                    # a method
        print(f'The {self.color} {self.brand} is driving!')

my_car = Car('Toyota', 'white')         # an object
my_car.drive()                          # The white Toyota is driving!
```

---

## 🏛️ The 4 Pillars of OOP

| Pillar | One-line meaning | Real-life example | Class |
|---|---|---|---|
| **Encapsulation** | Hide data and allow access only through safe methods | An ATM: you use buttons, you can't grab the cash | 17 |
| **Inheritance** | A child class **reuses** a parent's code | A `Student` **is a** `Person` | 15 |
| **Polymorphism** | Same method name, **different behaviour** | "Pay" by cash, card or wallet | 16 |
| **Abstraction** | Show **what** something does, hide **how** | You press "withdraw" without knowing how the bank checks your PIN | 16–17 |

---

## 📂 Classes in This Section

Every class file has the same layout:
- a **real-life explanation** at the top
- the **topics** and a **90-minute plan**
- numbered sections, each with an example
- **practice examples**, **common mistakes** and **exercises**

Run the file and read the output alongside the code.

| Class | Topics | File |
|---|---|---|
| **Class 14:** Classes, Objects & Constructors | Why classes, Class vs object, Attributes, `__init__()`, `self`, Default values, Methods, Changing & deleting attributes, Class vs instance attributes, `__str__()`, Lists of objects | [classes.py](Class%2014/classes.py) |
| **Class 15:** Inheritance | Parent & child classes, `super().__init__()`, Child's own methods, Method overriding, Extending with `super()`, Single / Multilevel / Hierarchical / Multiple inheritance, MRO, Bank account & Shapes examples | [inheritence.py](Class%2015/inheritence.py) |
| **Class 16:** Polymorphism | Built-in polymorphism (`len`, `+`), Duck typing, Overriding, Parent calling the child's method, Operator overloading (`__add__`, `__len__`, `__eq__`, `__gt__`), `NotImplementedError`, 🤖 Tools for an AI agent, Method overloading the Python way | [polymorphism.py](Class%2016/polymorphism.py) |
| **Class 17:** Encapsulation | Public / `_protected` / `__private`, Name mangling, Getters & setters, Private methods, `@property` & setters, Read-only properties, Bank account & Report card examples, The 4 pillars | [encapsulation.py](Class%2017/encapsulation.py) |

*(More classes will be added as the course progresses.)*

---

## 🧾 Quick Reference: OOP Syntax

| What | Syntax | Class |
|---|---|---|
| Create a class | `class Student:` | 14 |
| Constructor | `def __init__(self, name): self.name = name` | 14 |
| Create an object | `s = Student('Ali')` | 14 |
| Method | `def greet(self): ...` → `s.greet()` | 14 |
| Class attribute (shared) | `school = 'SMIT'` written inside the class body | 14 |
| Print nicely | `def __str__(self): return f'Student {self.name}'` | 14 |
| Inherit | `class Student(Person):` | 15 |
| Call the parent | `super().__init__(name)` / `super().method()` | 15 |
| Check the type | `isinstance(s, Person)` / `issubclass(Student, Person)` | 15 |
| Override | Write a method with the **same name** in the child | 15–16 |
| Operator overloading | `__add__` (`+`), `__eq__` (`==`), `__gt__` (`>`), `__len__` (`len()`) | 16 |
| Force children to write a method | `raise NotImplementedError` | 16 |
| Protected (a hint only) | `self._name` | 17 |
| Private (hidden) | `self.__name` | 17 |
| Getter / setter (Pythonic) | `@property` / `@name.setter` | 17 |

---

## 🤖 Why OOP Matters for Agentic AI

Almost every AI framework you'll use later in this course is built with classes:

- An **agent** is an object with attributes (name, instructions, tools, memory) and methods (`run()`, `chat()`).
- Every **tool** follows the same pattern, a class with a `run()` method. That's **polymorphism**: the agent calls `tool.run()` without knowing which tool it is. See section 9 of [Class 16](Class%2016/polymorphism.py).
- You'll create custom agents and tools by **inheriting** from the framework's base classes.
- API keys and settings are kept **private** inside objects, which is **encapsulation**.

> 💡 If you understand the 4 pillars, framework code will look much less scary!

---

## 💡 Tips for Learning OOP

- 🗣️ **Say it in English first.** "A Student **has** a name and **can** study" gives you the attributes and methods.
- 🧪 **Run every file** and match each line of output to the line of code that printed it.
- ✏️ **Do the exercises** at the bottom of each file. OOP only makes sense once you build your own classes.
- 🧱 **Start small.** Write one class and one method, run it, then add more.
- 🔍 Use `print(obj.__dict__)` to see all the attributes inside any object.

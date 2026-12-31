# 🚀 Python Advanced: OOP & Data Analysis

Welcome to **Python Advanced**! This section has two parts:

| Part | Classes | What you'll learn |
|---|---|---|
| 🏛️ **Object Oriented Programming** | 14–17 | Combine data and functions into **objects**. This is how real-world software is built, including the AI agents we'll create later in this course. 🤖 |
| 📊 **Data Analysis** | 18–22 | Load, clean, join, summarise and **visualise** real data with **NumPy**, **pandas**, **matplotlib** and **seaborn** |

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
| **Class 18:** Computing with NumPy 📓 | Python lists → NumPy arrays, Operating on arrays, Why arrays are faster, Multi-dimensional arrays, Reading climate data from a file, Arithmetic & broadcasting, Indexing & slicing, Other ways to create arrays | [Computing with Numpy.ipynb](Class%2018/Computing%20with%20Numpy.ipynb) |
| **Class 19:** DataFrames in Pandas 📓 | Series, DataFrame from a dictionary, `read_csv()`, `shape` / `info()` / `describe()`, Selecting columns, `loc[]` & `iloc[]`, Filtering (`&`, `\|`, `~`, `isin`), Sorting, New / renamed / dropped columns, `value_counts()`, `to_csv()` (🌸 Iris data) | [dataframe in pandas.ipynb](Class%2019/dataframe%20in%20pandas.ipynb) |
| **Class 20:** Cleaning Data & Dates 📓 | TSV files, `pd.to_datetime()`, the `.dt` accessor, Date maths, Missing values (`isna`, `dropna`, `fillna`), Fixing typos with `replace()`, `.str` methods, ⚠️ "Spot the mistake" with `fillna`, Labelling with `apply()` (🚲 Citi Bike + 💰 Loan data) | [advanced pandas.ipynb](Class%2020/advanced%20pandas.ipynb) |
| **Class 21:** Joining Tables 📓 | Relational data & keys, `merge()` (`inner` / `left` / `right` / `outer`), `suffixes`, `left_on` / `right_on`, Chained merges, Checking merges with `indicator=True`, `groupby()` basics, `concat()`, Data-quality problems (🏎️ Formula 1 data) | [pandas till end.ipynb](Class%2021/pandas%20till%20end.ipynb) + [F1 data](Class%2021/F1/) |
| **Class 22:** Advanced Pandas & Visualization 📓 | **Part A:** `groupby()` on many columns, Named `agg()`, Top-N per group, `transform()`, `cumsum()`, ⭐ `pivot_table()`, `pivot()`, ⭐ `melt()`, `crosstab()`, `pd.cut()` · **Part B:** matplotlib (Figure & Axes, line, bar, histogram, subplots, `savefig`), `pandas.plot()`, seaborn (`barplot`, `heatmap`, `boxplot`, `lineplot`) (🏎️ F1 data) | [pandas advanced and visualization.ipynb](Class%2022/pandas%20advanced%20and%20visualization.ipynb) |

📓 = Jupyter Notebook (see the [Notebook Guide](../Python%20Basic/Class%207/README.md)) · *(More classes will be added as the course progresses.)*

> 📦 **Data classes setup:** install the libraries once (inside your virtual environment):
> ```bash
> pip install numpy pandas matplotlib seaborn
> ```
> Every notebook reads its data with a **relative path** (e.g. `'F1/races.csv'`), so open the notebook from its own folder and it will just work.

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

## 📊 Quick Reference: Pandas & Charts

| Task | Code | Class |
|---|---|---|
| Read a file | `pd.read_csv('file.csv')`, `sep='\t'` for TSV, `encoding='latin1'` if utf-8 fails | 19–21 |
| Explore | `df.shape`, `df.info()`, `df.describe()`, `df.head()` | 19 |
| Select | `df['col']`, `df[['a', 'b']]`, `df.loc[rows, cols]`, `df.iloc[0:3]` | 19 |
| Filter | `df[(df['a'] > 5) & (df['b'] == 'x')]`, `df['c'].isin([...])` | 19 |
| Dates | `pd.to_datetime(df['col'])`, `df['col'].dt.year`, `(end - start).dt.days` | 20 |
| Missing values | `df.isna().sum()`, `df.dropna(subset=[...])`, `df['col'].fillna(0)` | 20 |
| Join tables | `a.merge(b, on='id', how='left')` | 21 |
| Stack tables | `pd.concat([a, b], ignore_index=True)` | 21 |
| Summarise | `df.groupby('a').agg(total=('c', 'sum'), avg=('c', 'mean'))` | 21–22 |
| Summary table | `pd.pivot_table(df, index='a', columns='b', values='c', aggfunc='sum')` | 22 |
| Wide → long | `df.melt(id_vars=[...], value_vars=[...])` | 22 |
| Chart | `fig, ax = plt.subplots()`, `df.plot()`, `sns.barplot(data=df, x=, y=)`, `sns.heatmap(table)` | 22 |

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

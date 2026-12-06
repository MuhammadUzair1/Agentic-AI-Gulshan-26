import math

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
        return math.pi * self.radius**2


a = Shape('Circle')
a.describe()

b = Rectangle(25,56)
b.area()
b.describe()

c = Circle(47)
c.area()
c.describe()


# --------------------------------------------------------------
# Example: Online Store Products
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


print('\n' + '=' * 20, 'Online Store', '=' * 20)
cart = [
    Product('Notebook', 200),
    DiscountedProduct('Shoes', 5000, 20),
    ImportedProduct('Headphones', 10000),
]
for item in cart:
    print(item)         # __str__ is inherited, final_price() is overridden

print('Cart total: Rs.', sum(item.final_price() for item in cart))



class employee:
    def __init__(self) -> None:
        self.role = "Employee"

    def describe(self):
        print("Role is:", self.role)

class manager(employee):
    def __init__(self) -> None:
        super().__init__()
        self.role = "Manager"

    def describe(self):
        print('Role is:', self.role)


e1 = employee()
e2 = manager()
e1.describe()
e2.describe()



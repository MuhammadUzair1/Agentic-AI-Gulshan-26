from typing import Any


class person():
    def __init__(self,name, age, gender) -> None:
        self.name = name
        self.__age = age # Private Variable
        self._gender = gender


    def describe(self):
        print(f'{self.name} is of age {self.__age}')

    def get_age(self):
        return self.__age

p = person('Uzair', 25, 'Male')
print(p.name)
print(p._gender)
# print(p.__age) private variable not accessible outside class
print(p.get_age())
p.describe()


# SETTER FUNCTION
class shape:
    def __init__(self, name, sides) -> None:
        self.name = name
        self.__sides = sides

    # getter function
    def get_sides(self):
        return self.__sides
    
    # setter function
    def set_sides(self, sides):
        if sides != 1 and sides != 2:
            self.__sides = sides
        else:
            print("Side can't be 1 or 2")
    
s = shape('Triangle', 3)
print(s.get_sides())

s.set_sides(2)
print(s.get_sides())


class vehicle:
    def __init__(self, model, brand, doors) -> None:
        self.model = model
        self.brand = brand
        self.__doors = doors # Private Variable

    def __validate(self, doors):
        if doors < 2:
            raise ValueError('NO CAR HAS LESS THAN 2 DOORS')
    
    def describe(self):
        self.__validate(self.__doors)
        print(f'This {self.brand} car has {self.__doors} doors and have model of {self.model}')



v = vehicle(2020, 'Audi', 4)
# v.__validate(1)
v.describe()

        
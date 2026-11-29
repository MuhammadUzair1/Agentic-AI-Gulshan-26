class person: # PARENT CLASS
    def __init__(self, fname, lname, age):
        self.firstname = fname
        self.lastname = lname
        self.personage = age

    def printname(self):
        print(f'Full name is {self.firstname} {self.lastname}')


class address: # PARENT CLASS
    def __init__(self, city, country):
        self.country = country
        self.city = city

    def address(self):
        print('Address of this person is', self.city+',', self.country)


class student(person):
    def __init__(self, fname, lname, age, grade):
        super().__init__(fname, lname, age) 
        self.grade = grade 

    def grading(self):
        print(f'Grade of student {self.firstname} is {self.grade}') 

class teacher(person):
    def __init__(self, fname, lname, age):
        super().__init__(fname, lname, age)


class athele(person, address):
    def __init__(self, fname, lname, age, city, country):
        person.__init__(self, fname, lname, age)
        address.__init__(self, city, country)




a = student('Uzair', "Khan", '24', 'F')
a.printname()
a.grading()


b = athele('Hasnain','', '22', 'Thar', 'Pakistan')
b.address()
b.printname()
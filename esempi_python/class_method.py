# Metodi di classe e metodi statici

class Person:
    def __init__(self, name, surname, age = 0):
        self.name = name
        self.surname = surname
        self.age = age
        self.inventory = []

    def add_to_inventory(self, item):
        self.inventory.append(item)

    def remove_from_inventory(self, item):
        self.inventory.remove(item)

    def is_person_old(self):
        return self.age > 50

    @classmethod
    def from_full_name(cls, full_name):
        name, surname = full_name.split(" ", 1)
        return cls(name, surname)

    @staticmethod
    def is_person():
        return True
    

# Esempio utilizzo metodi
luigi = Person("Luigi", "Verdi", 45)

luigi.is_person_old() # returns False
Person.is_person_old(luigi)  # Returns True, ma non si scrive mai così (bad practice!). Usate il modo luigi.is_person_old()

# Esempio utilizzo metodi di classe
fullname = "Mario Rossi"
person = Person.from_full_name(fullname)

person.is_person()  # Returns True
Person.is_person()  # Also returns True

not_person = 4
# not_person.is_person()  # Raises AttributeError: 'int' object has no attribute 'is_person'




# Esempio utilizzo metodi statici
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b != 0:
            return a / b
        return None

Calculator.add(5, 3)        # returns 8
Calculator.subtract(5, 3)   # returns 2
Calculator.multiply(5, 3)   # returns 15
Calculator.divide(5, 3)     # returns 1.6666666666666667
Calculator.divide(5, 0)     # returns None

# Dunder methods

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

    # Dunder methods (stands for "double underscore" methods)
    def __hash__(self):
        return hash((self.name, self.surname, self.age))
    
    # override str method
    def __str__(self):
        return f"{self.name} {self.surname}, {self.age} anni" # f-string: formattazione di stringhe

    def __repr__(self):
        return f"Person(name={self.name}, surname={self.surname}, age={self.age})"

    # override equality operator (==)
    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return (self.name, self.surname, self.age) == (other.name, other.surname, other.age)

    # override less than operator (<)
    def __lt__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return (self.age) < (other.age)

    # override greater than operator (>)
    def __gt__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return (self.age) > (other.age)


# Esempio utilizzo metodi dunder
luigi = Person("Luigi", "Verdi", 45)
luigi.age = 46

# Viene utilizzato il dunder method
print(hash(luigi)) # viene chiamato il metodo hash di Python, che al suo interno ha specificato come comportarsi in base al tipo di oggetto che gli è stato passato -> dunder method __hash__ perché abbiamo ridefinito il comportamento di hash per la classe Person

# Viene utilizzato il metodo built-in di Python
print(hash(4)) # viene chiamato il metodo hash di Python, che utilizza l'implementazione predefinita per gli interi


# N.B. il metodo hash deve essere chiamato solo con oggetti hashabili. Una lista non è hashabile poiché modificabile
# print(hash([1,2,3,4])) # TypeError: unhashable type: 'list'







# __str__ dunder method
print(str(luigi)) # Luigi Verdi, 46 anni
print(luigi) # Luigi Verdi, 46 anni

# N.B. viene chiamato il metodo __str__ che abbiamo definito anche se non lo abbiamo esplicitamente invocato perché print fa implicitamente str()






# __repr__ dunder method
repr_luigi = repr(luigi)
print(repr_luigi) # Person(name=Luigi, surname=Verdi, age=46)








# __eq__ dunder method
mario = Person("Mario", "Rossi", 50)
print(luigi == mario) # False
print(luigi == luigi) # True


waluigi = Person("Luigi", "Verdi", 46)
print(luigi == waluigi) # True perché i valori degli attributi sono uguali
# N.B. per la nostra definizione di __eq__ questi due valori sono considerati uguali, ma in certi casi questa definizione non è corretta (dipende dal contesto)






# __lt__ dunder method
print(luigi < mario) # True
print(luigi < waluigi) # False

# Qui, invece, viene utilizzato il metodo built-in di Python perché stiamo usando dei numeri e non degli oggetti Person 
print(luigi.age < mario.age) # True
print(luigi.age < waluigi.age) # False







# __gt__ dunder method
print(luigi > mario) # False
print(luigi > waluigi) # False

# Qui, invece, viene utilizzato il metodo built-in di Python perché stiamo usando dei numeri e non degli oggetti Person 
print(luigi.age > mario.age) # False
print(luigi.age > waluigi.age) # False








# Se facciamo l'override dei metodi lt, gt e eq possiamo fare il sorting degli oggetti 
john = Person("John", "Doe", 30)
matthew = Person("Matthew", "Doe", 25)
jennifer = Person("Jennifer", "Doe", 28)
anita = Person("Anita", "Doe", 28)


persone = [john, matthew, jennifer]
persone.sort()
print(persone) # [Matthew Doe, 25 anni, Jennifer Doe, 28 anni, John Doe, 30 anni]


# Test con lista di persone dove ci sono età uguali. Volendo si potrebbero aggiungere ulteriori criteri di ordinamento (es. se l'età è uguale, ordinare per nome)
persone = [john, matthew, anita, jennifer]
persone.sort()
print(persone) # [Matthew Doe, 25 anni, Jennifer Doe, 28 anni, Anita Doe, 28 anni, John Doe, 30 anni]



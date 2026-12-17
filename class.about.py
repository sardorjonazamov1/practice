'''
    (1) What is class?
    (2) Ordinary vs Static properties
    (3) Special Methods

'''

print('====== What is class? ======')
# Class - Blueprint for object creation!
# Structure > state, constructor, method


class Person():
    # state
    message = "Static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age
    # method

    def introoduce(self):
        print(f" {self.name} says, How do you do?")

    def sayAge(self):
        print(f"Hi I am {self.name}, and I am {self.age}.")

    @classmethod
    def explain(cls):
        print("Class: static method property executed!")


Person1 = Person("Justin", 25)
Person2 = Person("Martin", 35)
Person3 = Person("John", 23)

# ordinary state property
print("Person1's name:", Person1.name)

# ordinary method
Person1.introoduce()
Person2.sayAge()

print('====== Static properties ======')

# static state
new_message = Person.message
print("New message:", new_message)

# static method
Person.explain()

print('====== Special/Magic Methods ======')

# PYTHON'S MOST COMMON SPECIAL METHODS
# __init__, __new__, __str__, __call__, __getitem__, __eq__, __len__, ...


class Car():
    description = "This class makes cars"

    def __new__(cls, *args):
        print("* __new__ *")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    def start_enjine(self):
        print(f" The {self.name} started engine!")

    def stop_enjine(self):
        print(f" The {self.name} stopped engine!")

    def __str__(self):
        return f"The {self.name} was produced in {self.year}!"

    def __call__(self, *args, **kwds):
        print("the objec id called like a function")
        return True


my_car = Car("Ford Mustang GTD", 2025)
my_car.start_enjine()
my_car.stop_enjine()

print("--------------")
yourCar = Car("Toyota Supra GR", 2015)
print(yourCar)

print("--------------")
response = yourCar()  # look like function
print("Response:", response)

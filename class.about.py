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

#static state
new_message = Person.message
print("New message:", new_message)

#static method
Person.explain()
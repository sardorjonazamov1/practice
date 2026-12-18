'''
    (1) Encapsulation
    (2) Inheritence
    (3) Polymorphism

'''

print("====== Encapsulation ======")
'''
PHY, TypeScript, C++, JAVA => public, private, protectet
Python => name, __name, _name
JavaScript => name, #name, _name
'''


class Account():
    # state
    description = "The class for creating bank accounts"
    # constructor

    def __init__(self, owner, amount):
        self.__owner = owner
        self.__amount = amount

    # method
    def get_balance(self):  # self - for ordinary methods,  cls - for static methods
        print(f"Hi {self.__owner}, You have ${self.__amount} in your account .")

    def deposit(self, amount):
        print(f"Deposited: ${amount}")
        self.__amount += amount

    def withdraw(self, amount):
        print(f"Withdrawed: ${amount}")
        self.__amount -= amount

    @property  # getter method
    def holder(self):
        return self.__owner

    @holder.setter  # setter
    def holder(self, new_owner):
        print("holder name changing to:", new_owner)
        self.__owner = new_owner

    def change_owner(self, new_owner):
        self.__owner = new_owner

my_account = Account("Shawn", 1000)
my_account.get_balance()
print("-"*10)
my_account.deposit(4000)
my_account.withdraw(600)
my_account.get_balance()


print("-"*10)

# my_account.amount = 10000000
# my_account.owner = "Martin"
# my_account.get_balance()
try:
    result = my_account.__amount
    print("result:", result)
except Exception as err:
    print("No target amount:", err)
print("-"*20)

# getter & setter
account_owner = my_account.holder  # state holatda qabul qilib oladi
print("Owner:", account_owner)
# my_account.change_owner("John")
# print("my account holder:", my_account.holder)
my_account.holder = "John"
print("my account holder:", my_account.holder)

print("-"*20)

print("====== Inheritence ======")
# Parent Class


class Animal():
    # state

    description = "The clas is parent for animals"

    # constructor
    def __init__(self, voice):
        self._status = "Animal is alive!"
        self.voice = voice

    # method
    def make_voice(self):
        print(f"The animal can make voice: {self.voice}")
# Parent childga ozining propertylarini otkazish uchun majburiyat qoyadi
# Child Class


class Dog(Animal):
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def intoduce(self):
        print(f"{self.name} says {self.sound}-{self.sound}")

    def make_voice(self):
        print(f"The {self.name} can make voice: {self.voice}")

    def protect(self):
        print("Yes, I can protect you!")


class Cat(Animal):
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def intoduce(self):
        print(f"{self.name} says {self.sound}-{self.sound}")

    def play(self): # cls
        print("Yes, I can play with you, but only when I want to!")


class Fish(Animal):
    # state
    # constructor
    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def intoduce(self):
        print(f"{self.name} says {self.sound}-{self.sound}")

    def swim(self):
        print("Yes I can swim!")


dog = Dog("Rex", "WOW", True)
cat = Cat("Tom", "Meow", True)
fish = Fish("Nemo", "ZzZ", False)

dog.intoduce()
cat.intoduce()
fish.intoduce()

print("--------------------")
dog.make_voice()
cat.make_voice()
fish.make_voice()

print("--------------------")

print(Animal.description)
print(Cat.description)
print(fish.voice)
print(dog._status)


print("====== Polymorphism ======")
# bir xil methodning parent va child class larda turli shakllari bolishi
# fish > Fish > Animal > Object
dog.make_voice()
fish.make_voice()
a = isinstance(fish, Fish) #bu obyekt shu klassga (yoki uning voris klassiga) tegishlimi?
print(a)
b = isinstance(fish, Animal)  # Fish - false berdi
print(b)
c = isinstance(fish, object)
print(c)
# Pythonda hamma variable lar hosil bolgan classlar by default object(dan)ga extend bolgan ekan

data1 = issubclass(Fish, Animal) #Klass1 Klass2 dan meros olganmi?
data2 = issubclass(Animal, object)
print("Data:", data1, data2)
'''
(1) What is Object
(2) Iterable objects & Range
(3) DICTIONARY
(4) Error handling system
'''

from math import ceil, asin
import math
import array  # Package/module
print('====== What is Object ======')
# Ozining bir qancha state hamda method, property lariga ega bolgan mahsus data type

# Evereything is Object (in python)
print(type("Hello Worls"))
print(type(1000))
print(type(True))
print(type(array))
print(type(math))

# Paradigms > OOP & FUNCTIONAL PROGRAMMING
# OOP CONCEPTS => Abstraction | Encapsulation | Inheritance | Polymorphism
result = math.ceil(97.3)  # call
print(result)
result1 = math.asin(-1)  # call
print(result1)

print('====== Error handling system ======')
car_dict = dict(name="Ford Mustang GTD", maxSpeed=325,
                year=2026, electric=False)
try:
    print("passed here")
    # a = car_dict.speed
    result3 = car_dict["name"]
    print(result3)
except KeyError as err:
    print("No origin data property was found")
else:
    print("executed successfully")
finally:
    print("final closing topic")

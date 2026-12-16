'''
(1) What is Object
(2) Iterable objects & Range
(3) DICTIONARY
(4) Error handling system
'''

print('====== What is Object ======')
import array # Package/module
import math
from math import ceil, asin
# Ozining bir qancha state hamda method, property lariga ega bolgan mahsus data type

# Evereything is Object (in python)
print(type("Hello Worls"))
print(type(1000))
print(type(True))
print(type(array))
print(type(math))

# Paradigms > OOP & FUNCTIONAL PROGRAMMING
#OOP CONCEPTS => Abstraction | Encapsulation | Inheritance | Polymorphism
result = math.ceil(97.3) # call
print(result)
result1 = math.asin(-1) # call
print(result1)
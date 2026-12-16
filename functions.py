'''
(1) Define vs Call
(2) Parametr vs Argument
(3) Keyword vs Default Arguments
(4) Scope
'''

print('====== Define vs Call ======')
# built ins function > print() type()
# Function - reusable block of code
# instead of Block {} in JAVA, Python uses indentation!

# Define - (parametr)
def greet(a):
    print(f"How do you do, {a}?")


def greeting(b):
    print("Greeting is executed")
    return f"Hi {b}"


# Call -> execute - (argument)
greet("John")

result = greeting("Justin")
print("result:", result)



print('====== Keyword vs Default Arguments ======')

# Define
def give_greet(name, age=23):
    print("give_great ishga tushdi")
    return f"Hi {name}, you are {age} years old!"

result1 = give_greet(name="Max", age=28)
print("result1:", result1)

result2 = give_greet(name="John")
print("result2:", result2)

print('====== Scope ======')

b = 100 # 3
# Define
def calculate(a, b): # 2
    c = a * b # 1
    print (f"the c value is:", c)


# Call 
calculate(80, 5)
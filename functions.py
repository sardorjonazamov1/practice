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

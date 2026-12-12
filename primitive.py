print("===== number =====")
# in Java, variable is the name of storage location!
# in Python, variable is named reference!

count = 100
count_type = type(count)
# print("count:", count, count_type)
print(f"the count: {count} and type: {count_type}")  # format string

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)

print("===== string =====")
# Methods: Upper(), lower(), title(), find(), replace()

course = "AI Python Fullstack"
result3 = type(course)
print(f" The type of course: {result3}")

resultTitle = course.title()
print(f" Course title: {resultTitle}")

resultUpper = course.upper()
print(f" Course title in Uppers: {resultUpper}")

resultReplace = course.replace("Fullstack", "Masterclass")
print(f" The replacement is: {resultReplace}")
print(course)

print("===== boolean =====")
# Functions >  type(), input(), bool(), int(), str()
y = input("Give your value for Y:")
print("Y:", y)

result4 = y.isnumeric()
print(f"The input value is number: {result4}")

# Truthy: True, 100, -100, "MIT"
# Falsy: False, 0, "", None
testFalsy = "" or 100
print(f"Falsy value is: {testFalsy}")



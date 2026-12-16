
print('====== Iterable objects & Range ======')
# Iterable Objects => Takrorlanish hususiyatiga ega bolgan objectlar
# Iterable Objects > string dict tuple list range map filter


range_obj = range(3)
print("Range Object:", range_obj)
text = "MIT"
for letter in text:
    print(f"The lette: {letter}")


for ele in range_obj:
    print(f"The element: {ele}")

print('====== DICTIONARY ======')
# Dictionary = JSON Objects

person = {"name": "Mike", "age": 30, "married": True}
person_obj = dict(name="Mike", age=27, married=True)
print(f"The person: {person}")
print(f"The person_obj: {person_obj}")

name = person_obj["name"]
print(name)

# hob = person_obj["hobby"]
# print(hob)                  ---- error

#method get()
name1 = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f" the name: {name1}, hobby: {hobby} and the balance is {balance}")

del person_obj["married"]
for key in person_obj:
    print(f"the key :{key} => value {person_obj[key]}")



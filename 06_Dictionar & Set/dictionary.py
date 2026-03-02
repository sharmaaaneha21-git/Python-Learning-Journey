student = {
    "name": "Saumya Singh",
    "age": 25,
    "city": "Sultanpur"
}
print(type(student))
print(student)

# Accessing Values
print(student["name"])
print(student["age"])
print(student["city"])

# Adding or Updating Values
student["college"] = "ABC University"
student["age"] = 22
print(student)

# Removing Items
student.pop("city")
print(student)


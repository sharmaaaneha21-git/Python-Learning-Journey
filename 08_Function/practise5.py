# 4. Create a function full_name(fname, lname) that returns the full name 
# joined with a space.

# way-1
def full_name(fname, lname):
    return fname + " " + lname

result = full_name("Neha", "Sharma")
print(result)

# way-2
def full_name(fname, lname):
    return f"{fname} {lname}"

result = full_name("Neha", "Sharma")
print(result)
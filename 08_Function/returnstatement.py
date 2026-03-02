# return statement
def multiply(x = 5, y = 10):
    return x*y
result = multiply(5, 10)
print(result)


# another way

# function basic
def add():
    a = 5
    b = 5
    sum = a+b
    print("sum is ", sum)
add()
add()

# parameter and arguments

# Function Parameters 
def add(a, b):
    print("sum is:", a+b)
# Arguments
add(5, 10)

# or
def add(a, b):
    sum = a + b
    print("sum is:", sum)
# Arguments
add(50, 10)


# default value
def student(name="Saumya" , age=25):
    print(f"{name} is a {21} year old a intelligent girl")
student()
student("neha", 21)



# Return Statement 
def add(a,b):
    return a + b
result = add(10, 5)
print("sum is =", result)
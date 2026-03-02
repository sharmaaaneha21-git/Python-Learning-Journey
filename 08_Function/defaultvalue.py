# default value
# if no value is provided , a default value is used.

def show_age(name="Neha", age=21):  #default value is used
    print(f"{name} is {age} years old.")
show_age()


# example 2
def greet(name="Saumya"): 
    print("Hello", name) 
greet() 
greet("Riya") 
# function definition with parameter'
def greet(name):
    print("Hello!", name)

# function calling  with Arguments
greet("Neha")



# practise 2
# function definition with parameter'
def add(a,b):
    sum = a + b
    print("sum of a and b is : ", sum)  #or we can also write directly print("sum is:",a+b)
    print("sum is:",a+b)
    print("difference is:",a-b)
# function calling  with Arguments
add(5, 10)


# practise 3
# Write a function fav_food(food) that prints "Saumya loves <food>". 
def fav_food(food):
    print("Neha loves", food)
fav_food("litti chokha")



# # practise 1
#  Write a function show_age(name, age) that prints: "Saumya Singh is 21 
# years old."
def show_age(name, age):
    print(f"{name} is {age} years old.")
show_age("neha", 21)
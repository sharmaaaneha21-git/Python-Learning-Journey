# ● Local Variable: Defined inside a function — accessible only within it. 
# ● Global Variable: Defined outside any function — accessible everywhere.


# practise 1
# 1. Write a program with a local variable score inside a function and a global 
# one outside.
score = 100   # Global variable

def show_score():
    score = 50   # Local variable
    print("Inside function, score =", score)

show_score()

print("Outside function, score =", score)
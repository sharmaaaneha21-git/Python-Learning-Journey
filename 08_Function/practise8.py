# 2. Create a program using global keyword to modify a variable from inside 
# a function.

score = 100
def update_score():
    global score
    score = 400
    print("print the inside local score: ", score)
update_score()
print("print the outside local score: ", score)
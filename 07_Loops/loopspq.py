# #  Write a program to print all even numbers between 1 and 50 using a while 
# loop. 
# (Hint: Use the modulus operator % to check for even numbers.) 
# Example Output: 2 4 6 8 ... 50
num = 1
while(num<=50):
    if (num%2==0):
        print(num)
    num = num+2
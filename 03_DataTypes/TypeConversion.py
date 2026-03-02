# implicit ( automatic )
x = 5
y = 10.5
z = x + y
print(z)
print(type(z))

# explicit ( manual )
# Take a number as input, convert it to a float, and print both the original and 
# converted values with their data types.
num = input("Enter the number : ")
convertedValue = float(num)
print("original value is ", num, "data type of original value is : ", type(num))
print("converted value is ", convertedValue, "data type of converted value is : ", type(convertedValue))

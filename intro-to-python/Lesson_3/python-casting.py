#Type casting also known as type conversion is the process of changing a variable from one data type to another data type in python
#There may be times when you want to spcify a type on to a variable. This can be done with casting. Python is an object-orientated language, and as such it uses classes to define data types, including its primitives types.

# Casting in pyhon is therefre done using constructor function:
# int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)
# float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
# str() - constructs a string from a wide variety of data types, including strings, integer literal and float literals

x = 5
y = 2.9
z = '3' 
h = '2'

# print(type(z))
# print(x + y)
# print(float(h) + int(z))

age_input = "25"             
actual_age = int(age_input)       
next_year = actual_age + 1


score = 87
print('Your score is: ' + str(score))

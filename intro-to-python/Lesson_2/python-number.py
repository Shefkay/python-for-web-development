#Python numbers
# There are three numeric types in python: integer, is a whole number, positive of negative, without decimals, of unlimited length.

#Built-in Number tpes
# int
# float
# complex

"""
int or integers: positive or negative whole numbers of unlimited. They can also be written in binary (0b), octal (0o), or hexadecimal (0x).

float or floating-point numbers: Number containg decimal points or written in scientific notation (e /E). Supports special values like infinity (float('inf'))

complex or complex numbers: Numbers containg a real part and an imaginary part, written with a trailing j or J.
"""

x = 5 # int
y = 2.5 # float
z = 1j # complex

# print(type(z))

# Type Conversion
# We can convert from one type to another type with the int(), float(), and complex() method

x = 3
y = 2.8
z = 1j
# print(x)

#convert from int to float
a = float(x)
# print(a)

#convert from float to int
b = int(y)
# print(b)

#convert from int t complex
c = complex(x)
# print(c)

# note: We cannot convert complex numbers into another type.



#Random Number
#Python does not have a random() function to make a random number, but python has a built-in module called random that can be used t make random numbers
#Example
#Import the random module, and display a random number from 1 to 9

import random
rand = random.randrange(1, 10)
print(rand)

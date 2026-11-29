#Variables is a named container or label used to store data value
# How to create a variable
# Unlike languages like Java, C++, or JavaScript, Python has no command for declaring a variable. A variable is created the moment you first assign a value to it using the equal sign (=) operator.
# age is the variable name, and 13 is the value store in it.
age = 13
age = 12
name = 'Faaihza'
Name = 'Malik'

# print(age)
# print(name)

#casting
# when we want to specify the data type of a variable, this can be done with casting.
x = str(3) # x will be "3"
y = int(3) # y will be 3
z = float(3) # z will be 3.0

# Type
# type can be use to get the data type of a variable with the type() function.
x = 5.3
y = 'Ahmed'
# print(type(x))
# print(type(y))



#Python - Variable Names
# A variable can have a short name like x and y or a more descriptive name (age, carname, total_volume).
"""
Rules for Python variables
- A variable name must start with a letter or the underscore character
- A variable name cannot start with a number
- A variable name can only contain alpha-numeric characters and underscore (A-z, 0-9, and _)
- Variable names are case-sensitive (age, Age and AGE are three different variables)
- A variable name cannot be any of the python keywords (in, is, for, while, input etc).

Example 
legal variable names:
myname = 'Malik'
my_name = 'Malik'
_my_name = 'Malik'
myName = 'Malik'
MYNAME = 'Malik'
myname2 = 'Malik'

Example
Illegal variable names:
2myname = 'Malik'
my-name = 'Malik'
my name = 'Malik'
"""

# Multi wrd variable name
# Variable names with more than one word can be difficult to read
# There are several techniques we can use to make them more readable
# Camel Case
myVariableName = 'Faaizah'
# Pascal Case
MyVariableName = 'Faaizah'
# Snake Case
my_variable_name = 'Faaizah'


#Assign Multiple Values
# Python allows you to assign values to multiple variables in one line
x,y,z = 'Mango', 'Cherry', 'Orange'
# print(x)
# print(y)
# print(z)



# One value to Multiple variables
x = y = z = 'Banana'
# print(x)
# print(y)
# print(z)


#Unpack a Collection
# if you have a collection of values in a list,tuple etc. Python allows you to extract the values into variables. This is called unpacking.
#Example: Unpack a list
fruits = ['apple', 'mango', 'cherry']
x,y,z = fruits
# print(x)
# print(y)
# print(z)



#Output Variables
# The print() function is often used to output variables.
x = "Python is awesome"
# print(x)

# In the print() function, you can output multipple variables, separated by a comma:
x = 'Python'
y = 'is'
z = 'awesome'
# print(x,y,z)

# You can also use the + operator to output multiple variables
# print(x + y + z)
# For numbers, the + character works as a mathematical operator
x = 5
y = 10 
# print(x + y)
# Using the print() function, when you try to combine a string and a number with the + operator, python will give you an error
x = 5
y = "Ahmed"
# print(x + y)
# The best way to output this variables in the print() functon is to separate them with commas, which even support different data types.
# print(x, y)



# Global Variables
# is a variable that are created outside of a function, as in all of the examples in the previous lesson, are known as global variables
#Global variables can be used by everyone, both inside of functions and outside.
#Example
# x = 'awesome'
# def myfunction():
  # print('Python is ' + x)
# myfunction()
# print(x)

# If you create a variable with the same name inside a function, this variable will be local, and can oonly be used inside the function. The global variable with the same name will remain as it was, global and with the original value

x = 'awesome'
def myfunction():
  x = 'fantastic'
  print('Python is ' + x)
myfunction()

print('Python is ' + x)
#Modules
# A modules is a single file containing resuable code like functions, classes, and variables, while a package is a directory that groups related modules together.


# What is a modules: A module is simply a python file containing code that you can resuse in another python file.

# you can import the module: calculator

# import calculator

# print(calculator.add(10, 5))
# print(calculator.subtract(10, 5))

# Instead of rewriting the function in modules-and-packages.py, we resued them from calculator.py


# from ... import
# are another way to import a function
# from calculator import add
# print(add(20,10))


# Variables in Modules
# The modules can contain functions, as alreadly described, but also variables of all types (arrays, dictionaries, objects etc)


# import the module named mymodule, and access the person dictionary

# import mymodule

# name = mymodule.person['name']
# car = mymodule.mycar
# print(car)
# print(name)

# or

from mymodule import person, mycar

car = mycar
country = person['country']
print(country)

# Importing multiple function
# student.py
def greet_student(name):
  print(f'Welcome {name} to Python Web Development')

def student_course(name, course):
  print(f'{name} is learning {course}')

# main.py
# from student import greet_student, student_course
greet_student('Faaizah')

student_course('Faaizah', 'Python web development')


# Built-in Modules
# python comes with many modules alreadly insstalled.
print()
import math
# The math module gives us useful mathematical functions.
squre_root = math.sqrt(25)
print(squre_root)

# means: to calculate the square root

mypow = math.pow(2,3)
print(mypow)

pi = math.pi
print(pi)


import random

number = random.randint(1, 10)
print(number)
print()

code = random.randint(1000, 9999)
print(f'Verification code: {code}')
print()


import datetime

today = datetime.date.today()
print(today)

now = datetime.datetime.now()
print(now)
# A function is a block f code which only runs when it is called.
# A function is a resuable block of code that performs a specific task.
# A functin can return data as a result.

# we create a function using the def keywrd.
def greet():
  print('Hello, Faaizah')

# def means define a function
# greet is the function's name
# () is where we will eventually put information the function needs
# : stats the function's code block
# print('Hello, Faaizah') is the code that belongs to the function.

# Important: defining a function des not run it.
# you need to call it.
# greet()

# why functions are important
# imagine you have this:
# print('Hello, Faaizah')
# print('Hello, Faaizah')
# print('Hello, Faaizah')
# print('Hello, Faaizah')
# print()

# instead:
# greet()
# greet()
# greet()
# greet()
# print()

# functions help us:
# -avoid repeating code
# -organize our programs
# -make code easier to understand
# -make code easier to maintain
# - resue code

def welcome():
  print('Welcome to Shedev')

# welcome()
# welcome()
# print()


# Function Names
# Function names follow the same rules as variable names in python
# A funcion name must start with a letter or underscore
# A function name can only contain letters, numbers, and underscores
# Function names are case-sensitive (myFunction and myfunction are different)

# Valid functionnames:
# calculate_sum()
# _private_function()
# myFunction2()


# Function with a parameter
def greet(name): # name is called a parameter
  print(f'Hello, {name}') # statement

# Parameter: is the variable inside the function definition

# Instead of always says "Hello, Faaizah", we can tell the function who to greet.
#greet('Faaizah') # Faaizah is an argument
#greet('Ahmed') # Ahmed is an argument
# Argument: is the actual value we provide when calling the function
# print()

# Multiple Parameters
def introduce(name, age):
  print(f'My name is {name}')
  print(f'I am {age} years old')

# introduce('Faaizah', 16)
# introduce('Ahmed', 18)

# print()

# another example
def student_info(name, course, age):
  print(f'Name: {name}')
  print(f'Course: {course}')
  print(f'I am {age} years old')

# student_info('Faaizah', 'Python', 16)
# print()

# Function with a calculation
# function can perform calculation
def add_numbers(a, b):
  print(a + b)

# add_numbers(10, 5)
# add_numbers(14, 20)
# print()

# Notice that we dn't have to rewrite:
# print(10 + 5)
# print(14 + 20)


# return
# functions can return valuse using the return statement

def  add(a,b):
 print(a + b)

# add(2, 3)
# print()

# But sometimes we don't want to simply print the result.
# We want the functin to give the result back to us so that we can use it somewhere else. That's what return does.
# example
def add(a,b):
  return a + b

result = add(4, 6)
new_result = result * 2
# print(new_result)
# This distinction between print() and return is extremely important for backend/ web development

# Why return is important for web development
def calculate_total(price, quantity):
  return price * quantity

total = calculate_total(5000, 3)
# print(total)
# the total values was returned, we can use it elsewhere
discount = total * 0.1
# print(discount)
final_price = total - discount
# print(final_price)
# print()


# Returning different Types of Data
# A function can return a string
def get_name():
  return 'Faaizah'

name = get_name()
# print(name)

# it can return a number
def get_age():
  return 17

# it can return a Boolean
def is_adult(age):
  return age >= 18

result = is_adult(23)
# print(result)


# return Stops the Function
# example
def test():
  print('start')
  return
  print('end')

# test()
# print()
# why didn't 'end' print? because return immediately exits the function.


# Returning a Calculation
# Let's create a student result function
def calculate_average(math, english, python):
  total = math + english + python
  average = total / 3
  return average

average = calculate_average(80, 70, 90)
# print(f'Average: {average}')
# print()
# Notice how we're reusing something you've already learned.
# This is exactly how we start turning our earlier programs into organized resuable functions.


# Returning Multiple Values.
# Python can return more than one value
def calculate_scores(math, english, python):
  total = math + english + python
  average = total / 3
  return total, average

total, average = calculate_scores(80, 70, 90)
# print(f'Total: {total}')
# print(f'Avearge: {average}')
# print()

# Default Parameters
# Sometinmes we want a parameter to have a default value if the user doesn't provide one.

def greet(name='Guest'): # name has a default value of 'Guest'
  print(f'Hello, {name}')

greet('Faaizah') # Hello, Faaizah 
greet('Ahmed') # Hello, Ahmed
greet()
print()

def calculate_discount(price, discount=10): # discount has a default value of 10
  return price - (price * discount / 100)

print(calculate_discount(1000, 5))
print(calculate_discount(1000))


# Arguments Keyword
# When calling a function, you can specify the arguments by name, so that you don't have to remember the order of the parameters.
# So far we've mostly passed arguments base on position:
def studnent_info(name, age, course):
  print(name)
  print(age)
  print(course)

student_info('Faaizah', 16, 'Python') # positional arguments
print()

# But we can explicitly specify the arguments names:
student_info(age=16, course='Python', name='Faaizah') # keyword arguments
# These are called keyword arguments.
# The advantage is that you can make the function call clearer, you can even change the order just as we did above. Python still knows which value belongs to which parameter
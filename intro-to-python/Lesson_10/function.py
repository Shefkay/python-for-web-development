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


# python *args and **kwargs

# Sometimes we don't know how many arguments will be passed to a function. In such cases, we can use *args and **kwargs to handle variable number of arguments.
# *args allows us to pass a variable number of non-keyword arguments to a function.

# Arbitrary Arguments (*args)
# If you do not know how many arguments will be passed into your function, add a * before the parameter name in the function definition.
# This way, the function will receive a tuple of arguments and can access the items accordingly:
# Example
# Using *args to accept any number of arguments:
def my_function(*kids):
  print(f'The youngest child is {kids[2]}')

my_function('Emil', 'Tobias', 'Linus') # This will raise an error because the function is expecting only one argument.

def square(*n):
  return n[0] * n[0]
print(square(5, 4, 10)) # Output: 25

print()

# What is *args?
# The *args parameter allows a function to accept any number of positional arguments. It collects them into a tuple, which can be accessed within the function.
# Inside the function, args becomes  tuple containing all the passed arguments.

# Example:
# Accessing individual arguments using *args:
def my_function(*args):
  print(f'Type of args: {type(args)}') # Output: <class 'tuple'>
  print(f'First argument: {args[0]}') # Output: Emil
  print(f'Second argument: {args[1]}') # Output: Tobias
  print(f'All arguments: {args}') # Output: ('Emil', 'Tobias', 'Linus')

my_function('Emil', 'Tobias', 'Linus')
print() 


# Using *args with Reular Arguments
# You can combine regular paramters with *args. Regular parameters must come before *args in the function definition.
# Example:
def my_function(greeting, *names):
  for name in names:
    print(f'{greeting}, {name}')

my_function('Hello', 'Emil', 'Tobias', 'Linus') 

# In the example, 'Hello' is assigned to greeting, and the rest are collected in names.


# Practical Example of *args
# *args is useful when you want to create functions that can handle a variable number of inputs, such as summing numbers or concatenating strings.
# Example:
# A function that calculates the sum of any number of values:
def calculate_sum(*numbers):
  total = 0
  for number in numbers:
    total += number
  return total

print(calculate_sum(1, 2, 3)) # Output: 6
print(calculate_sum(10, 20, 30, 40)) # Output: 100
print(calculate_sum(5)) # Output: 5

print()
# Example
# Finding the maximum value:
def find_maximum(*numbers):
  if len(numbers) == 0:
    return None
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(find_maximum(3,7,2,9,10)) # Output: 9


# Why *args matters
#  You don't have to know beforehand how many values the user will provide.
# This can be useful for things like:
# - calculating multiple prices
# - process multiple scores
# - combine multiple values


# **kwargs
# If you do not know how many keyword arguments will be passed into your function, add two asterisks ** before the patameter name in the function definition. This way, the function will receive a dictionary of arguments and can access the items accordingly:
# Example
# Using **kwargs to accept any number of keyword arguments:
def my_function(**kid):
  print(f'His last name is {kid["lname"]}')

my_function(fname = 'Tobias', lname = 'Refsnes')


# What is **kwargs?
# The **kwargs parameter allows a function to accept any number of keyword arguments. Inside the function, kwargs becomes a dictionary containg all the keyword arguments.
# Example:
def my_function(**myvar):
  print(f'Type of myvar: {type(myvar)}') # Output: <class 'dict'>
  print(f'First name: {myvar["fname"]}') # Output: Tobias
  print(f'Age: {myvar["age"]}') # Output: 25
  print(f'City: {myvar["city"]}') # Output: Lagos
  print(f'All keyword arguments: {myvar}') # Output: {'fname': 'Tobias', 'age': 25, 'city': 'Lagos'}

my_function(fname = 'Tobias', age = 25, city = 'Lagos')
print()

# Using **kwargs with Regular Arguments
# You can combine regular parameters with **kwargs. Regular parameters must come before **kwargs in the function definition.
# Example:
def my_function(username, **details):
  print(f'Username: {username}')
  print('Additional Details:')
  for key, value in details.items():
    print(f'{key}: {value}')

my_function('john_doe', age=30, city='New York', occupation='Engineer')
print()

# Combining *args and **kwargs
# You can use both *args and **kwargs in the same function. Regular parameters must come first, followed by *args, and then **kwargs.
# Example:
def my_function(title, *args, **Kwargs):
  print(f'Title: {title}')
  print(f'Positional Arguments: {args}')
  print(f'Keyword Arguments: {Kwargs}')

my_function('User Info', 'Emil', 'Tobials', age=25, city='Lagos', occupation='Engineer')



# Scope & Gloal / Local Variables
# We're going to learn:
# 1. Local Variables
# 2. Global Variables
# 3. Function Scope
# 4. Global Keyword

def greet():
  message = 'Hello, Faaizah' # message is a local variable
  print(message)
greet()

#print(message) # This will raise an error because message is not defined outside the function.

# Scope: A variable is only available from inside the region it is created. This is called scope.

# Local scope: A variable created inside a function belongs to the local scope of that function, and can only be used inside that function.

# Example:
# A variable created inside a function is available inside that function:
def myfunc():
  x = 300 # x is a local variable
  print(x)

myfunc() # Output: 300


# Function Inside a Function
# As explained in the example above, the variable x is not available outside the function, but it is available for any function inside the function:
def myfunc():
  x = 300 # x is a local variable

  def myinnerfunc():
    print(x) # x is available here

  myinnerfunc()
myfunc() # Output: 300


# Global Scope
# A variable created in the main body of the Python code is a global variable and belongs to the global scope. Global variables are available from within any scope, global and local.
# Example:
# A variable created outside of a function is global and can be used by anyone:
x = 300 # x is a global variable

def myfunc():
  print(x) # x is available here

myfunc() # Output: 300

print(x) # Output: 300


# Naming Variables
# If you operate with the same variable name inside and outside of a function, Python will treat them as two separate variables, one available in the global scope (outside the function) and one available in the local scope (inside the function):
# Example:
# The function will print the local x, and then the code will print the global x:
x = 300 # global variable

def myfunc():
  x = 200 # x is a local variable
  print(x) # prints the local x

myfunc() # Output: 200
print(x) # Output: 300


# Global Keyword
# If you need to create a global variable, but are stuck in the local scope, you can use the global keyword. The global keyword makes the variable global.
# Example:
# If you use the global keyword, the variable belongs to the global scope:
def myfunc():
  global x # declare x as global
  x = 300 # x is now a global variable

myfunc() # Output: 300
print(x) # Output: 300

# Also, use the global keyword if you want to change a global variable inside a function.
# Example:
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:
x = 300 # global variable

def myfunc():
  global x # refer to the global variable
  x = 200 # change the value of the global variable

myfunc() # Output: 200
print(x) # Output: 200
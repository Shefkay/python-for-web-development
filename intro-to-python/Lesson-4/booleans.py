# Boolean is a built-in data type (bool) that represents one of two values: True or False. Booleans are the foundation of logic, decision-making, and control flow in programs.
# In programming you often need to know if an expression is True or False.
# You can evaluate any expression in Python, and get one of two answers, True or False.
# When we compare two values, the expression is evaluated and python returns the boolean answer

a = 10 > 9
b = 10 < 9
c = 10 == 9
# print(c)

# when we run a condition in an if statement, python returns True or False
x = 200
b = 33

if b > x:
  print('b is greater than x')
else:
  print('b is not greater than x')


# Evaluate Values and Variables
# The bool() function allows us to evaluate any value, and give us True or False in return.
print(bool('Hello'))
print(bool(15))

# Most Values which are True
# Almost any value is evaluated to True if it has some sort of content
# Any string is True, except empty strings.
# Any number is True, except 0
# Any list, tuple, set, and dictionary are True, except empty ones

bool('abc')
bool(123)
bool(['apple', 'cherry'])


# some values are False
# in fact, there are not many values that evaluate fo False, except empty values, such as (), [], {}, "", the number 0, and the value None. And of course the value False evaluates to False

bool(False)
bool(None)
bool(0)
bool('')
bool(())
bool([])
bool({})
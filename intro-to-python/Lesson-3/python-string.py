# String is Text in programming language

# A string is a sequence of characters used to present textual data. Strings are created by enclosing characters in either single quotes '...' or double quotes "...".
#One of the most important cpncepts to understand is string immutability: once a string is created, its character cannot be changed or update directly

# Single or double quotes (both work the same)
name = "Malik"
city = 'Lagos'

#Multiline strings using triple qoutes
multiline = """This string spans 
multiple lines.
the
"""

multilineSig = '''This string spans 
multiple lines'''

# print(name)
# print(city)
# print(multiline)


# String are Arrays
# Like many other popular programming languages, string in python are array of unicode characters.
# However, Python does not have a character data type, a single character is simply a string with a length of 1.
# Square brackets can be used to access elements of the string

#Getting the character at position 1 (remember that the first character has the positon 0)
name = "Malik"
# print(name[2])

# Looping Through a String
# Since string are arrays, we can loop throgh the character in a string, with a for loop.
# for names in name:
#   print(names)

# print()

# for x in 'Apple':
#   print(x)


# String Length
# To get the length of a string, using the len() function.
x = 'Nigeria is a'
# print(len(x))


# Checking String
# To check if a certain phrase or character is present in a string, we can use the keyword in.
# Example: Check if "free" is present in this text
text = 'The best things in life are free!'
# print('in' in text)

# using the if statement
text = 'The best things in life are free!'
# if 'kind' in text:
  # print("Yes, 'free' is present")


x = 'Welcome'
# print(x[3])

txt = "Hello World"


# Python Slicing Strings
# String slicing allows you to extract a specific portion of a string by referencing its index

# The core Syntax
# string[start:end:step]
# strat: The index where the slice begins which inclusive 0 0r 1 r 2
# end: The index where the slice stops
# step: the increment value, which determines how many character to skip
# exampl:
b = 'Hello, World!'
# print(b)

c = b[:5]
d = b[7:]
# print(d)


# python has a set of built-in methods that yu can use on strings
# Upper Case
# print(b.upper())

# Lower Case
# print(b.lower())

# Remove Whitespace
# Whitespace is the space before and/or after the actual text, and very often you want to remove this space
# The strip() method removes any whitespace from the beginning or the end:
n = '   hello, world   '
# print(n)
# print(n.strip())

# Replace String
# The replace() method replaces a string with another string
a = 'Hello, World'
# print(a.replace('H', 'M'))


# String Concatenation
# To concatenate, means to join two strings together using the + operator
a = 'Hello'
b = 'World'
n = 30
c = a +' '+ b +' '+ str(n)
# print(c)


# String Formatting
# The preferred morden way to insert variables and expressions directly into text via f-string.
# F-String was introduced in Python 3.6, and is now the preferred way of formatting strings
# To specify a string as an f-string, simply put an f in frnt of the string literal, and add curly brackets {} as placeholders for variables and other operations
a = 'Hello'
b = 'World'
n = 30
c = f'{a} {b} the number is {n}'
# print(c)

name = 'Faaizah'
age = 14

print('My name is '+ name + ' and i am '+ str(age) + ' years old.') # using the concatenate
print(f'My name is {name} and i am {age} years old') # using the f-string
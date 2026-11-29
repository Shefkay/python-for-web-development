# Oerators are special symbols used to perform operations on values and variables. The values that an operator acts upon are called operands.
# Operators are used to perform operations on variables and values

# Python divides the operators in the following groups:
# Arithmetic operators
# Assignment operators
# Comparison operators
# Logical operators
# Identity operators
# Membership operators
# Bitwise operators

# Arithmetic operators
# Arithmetic operators are used with numeric values to perform common mathematical operations:

x = 10
y =3

# print(x + y) # Addition 13
# print(x - y) # Subtraction 7
# print(x * y) # Multiplication 30
# print(x / y) # Division (always return a float) 3.333333....
# print(x // y) #Floor Division (runds down to nearest integer) 3
# print(x % y) # Modulus (returns the remainder) 1
# print(x ** y) # Exponentiation (power) 1000


# Assignment operators
# Are used to assign values to variables. You can combine them with arithmetic operatrs for shorthand updates

a = 14
b = 4

# b = b + 1
b += 1
# print(b)

# a = a - 5
a -= 5
# print(a)

# b = b * 2
b *= 2
# print(b)

# a = a / 2
a /= 2
# print(a)




# Comparison operators
# These operators compare two values and always return a Boolean value (True or False)
x = 10
y = 3

# print(x == y) # Equal to
# print(x != y) # Not equal to
# print(x > y) # Greater than
# print(x < y) # Less than
# print(x >= y) # Greater than or equal to
# print(x <= y) # Less than or equal to


# Logical operators
# It is used to combine conditional statements
# and: it returns True if both statements are true (x > 5 and y < 5)
# or: it returns True if at least one of the statement s true (x > 5 or y > 5)
# not: it reverses the result (it return False if the result is True )

x = 5
# print(x > 0 and x < 10)
# print(x < 5 or x > 3)
# print(not (x > 3 and x <10))


# not True = False
# not False = True


# Identity Operators
# It is used to compare objects, not if they are equal, but if they actually point to the exact same memory locatin.
# is: Returns True if both variables point to the same object.
# is not: Rturns True if both variables point to different objects

x = ['apple', 'banana']
y = ['apple', 'banana']
z = x
# print(x is z)
# print(x is y)
# print(x == y)
# print(x is not y)

a = [1,2]
b = [1,2]
c = a
# print(c is a) # True
# print(a is b) # False
# print(a == b)  # True

# Difference between is and ==
# is: checks if both variable point to the same object in the memory
# ==: checks if the values of both variables are equal




# Membership operators
# It is used to test if a sequence such as a string, list, or tuple contains a specific value
# in: returns True if the value is present in the sequence.
# not in: returns True if the value is not present in the sequence

fruits  = ['apple', 'mango', 'cherry']
# print('apple' in fruits)
# print('orange' not in fruits)

text = 'Hello world'
# print('H' in text)
# print('hello' in text)
# print('z' not in text)



# Operator Precedence
# is determins the order in which operators are evaluted in an expression. Operatrs with higner precedence are evalued before operators with lower precedence.

# 1 () has the highest precedence
# 2 **
# 3 *, /, //, %
# 4 +, -
# 5 ==, !=, >, >=, <, <=, is, is not, in, not in
# 6 not, and, or
# 7 if - else
# 8 =. +=, -=, *=, /= Lowest

result = (5 + 3) * 2
# print(result)

result1 = (100 / 10) * 5
# print(result1)

print((6 + 3) - (6 + 3))
print(100 + 5 * 3)


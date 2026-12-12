# Python Data Types
# Data type is a classification that tells the interpreter how you intend to use a specific piece of data.

# Built-in Data types
#In programming, data type is an important concept.
#Variables can store data of different types, and different types can do different things.
#Python has the following data types built-in by default.
"""
1. Text Type: string or str
2. Numeric Type: intgar or int, float, complex
3. Sequence Type: list, tuple, range
4. Mapping Type: dict or dictionary
5. Set Type: set, frozenset
6. Boolean Type: bool
7. Binary Types: bytes, bytearray, memoryview
8. None Type: NoneType
"""

#We can get the data type of any object by using the type() function:
x = 5
y = '5'
z = 2.1
d = 1j
p = ['apple', 'mango']
f = ('apple', 'mango')
g = range(6)
u = {'name': 'Malik', 'age': 12}
t = {'apple', 'banana'}
k = frozenset({'apple', 'cherry'})
l = True
e = b"Hello"
h = bytearray(3)
j = memoryview(bytes(5))
n = None
print(type(n))
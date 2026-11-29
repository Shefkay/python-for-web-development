# Tuple is a built-in data collectin that is ordered, unchangeable(immutable), and allows duplicate values. Tuples are written with round brackets () and are primarily used to safeguard data that should not be modified after creation

# Tuples are used to store multiple items in a single variable.

student = ('Malik', 12, 'Python')

# student1 = ['Malik', 12, 'Python']
# student1[0] = 'John'
print(student)

# Tuple can also be created without the parentheses
fruit = 'Mango', 'Kiwi', 'Cherry'
print(type(fruit))

fruit = ('Mango', 'Kiwi', 'Cherry', 'Mango')
print(fruit)
print(len(fruit))

a = ('Banana',)
print(a)

# The tuple() constructor
thisstuple = tuple(('apple', 'mango', 'cherry'))
print(thisstuple)


# How to access tuple items
print(fruit[0])
print(student[0])
print(student[1])
print(student[2])

# negative indexing
print(thisstuple[-3])
print(fruit[-2])

# Tuple slicing
skills = ('HTML', 'CSS', 'JavaScript','HTML', 'Python', 'Django')
print(skills[1:4])

# skills[0] = 'Java'
print(skills)

# tuple  count(): tells you how many times a value appears
numbers = (10, 20, 10, 30, 10)
print(numbers.count(10))
print(skills.count('HTML'))

# tuple index(): it tells you the position of a value
print(skills.index('JavaScript'))

# looping through a tuple
skills = ('HTML', 'CSS', 'JavaScript','HTML', 'Python', 'Django')
for skill in skills:
  print(skill)

# buit in functin sum(), max(), min()
numbers = (10, 20, 10, 30, 10)
print(f'Total: {sum(numbers)}')
print(f'Highest: {max(numbers)}')
print(f'Lowest: {min(numbers)}')

# unpacking a tuple: when we create a tuple, we normaly assign values to it. This is call "packing" a tuple
skills = ('HTML', 'CSS', 'JavaScript')
# in python, we are also allowed to extract the values back into variables. This is call  unpacking
print(skills)
(course1, *course2) = skills
print(course1)
print(course2)
# print(course3)
# Note: The number of variable must match the number of values in the tuple, if not, you must use an asterisk to collect the remaining values as a list.
# set is a buil-in data 
# set are used to store multiple items in a single variable
# set is a built-in, unordered collectin of unique items.
# set  is a collection which is unordered, unchangeable, and unindexed.
# A set is a collectin f values where duplicates are automatically removed.

myset = {'apple', 'banana', 'cherry', 'apple'}
# print(myset)
# print(type(myset))

# Note: set items are unchangeable, but you can remove items and add new items
# Note: set are unordered, so you cannot be sure in which order the items will appear.
# Once a set is created, you cannot change its items, but you can remove items and add new items

thisset = {'apple', 'banana', 'cherry', True, 1, 2, 0, False}
# Note: The values True and 1 are considered the same value in sets, and are treated as duplicates
# print(thisset)
# print(len(thisset))

# The set() constructor
thisset = set(('apple', 'mango'))

# Access set values
# We cannot access items in a set by referring to an index or a key.
# But you can loop through the set items using a for loop, or ask if a specified value in a set, by using the in keyword.

# for x in thisset:
#   print(x)

# print('apple' in thisset)
# print('cherry' not in thisset)

# adding items to set
# To  add one item to a set use the add() method
thisset.add('cherry')
# print(thisset)

# To add items from anoter set ino the curent set, use the update() method
thisset = {'apple', 'banana', 'orange'}
tropical = {'pineapple', 'mango', 'cherry'}

thisset.update(tropical)
# print(thisset)

# Removing items from set
# To remove an item in a set, we use the remove(), or the discard() method
thisset.remove('mango')
# print(thisset)

# But there's something important: if 'mango' doesn't exist in the set
# thisset.remove('mango')
# print(thisset)
# Note: if the item to remove does not exist, remove() will raise an error.
thisset.discard('orange')
# print(thisset)

thisset.discard('orange')
# print(thisset)

# discard() method is safer than remove() method

# The clear() method empties the set
# thisset.clear()
# print(thisset)

# the del keyword will delete the set completely
# del thisset
# print(thisset)

# Set concept 2: set operations
# let imagine two groups of students

class_a = {'Sherif', 'Ahmed', 'Malik', 'Idris'} 
class_b = {'Malik', 'Ibrahim', 'Faahizah', 'Idris'}
# Some student are in both classes.
# 1. Union operator: to combine both sets, using |
all_students = class_a | class_b
print(all_students)
# This gives all unique students frm both sets

# 2. Intersetion operator: find what they have in common, using &
both_classes = class_a & class_b
print(both_classes)

# 3. Difference: Find what exists in one set but not in another set -
only_class_a = class_a - class_b
print(only_class_a)



# comparing sets
# sometimes in web development, we need t ask questions like:
# Does this user have all the permission required for this page?
# Does this student belong to all these courses
# Python gives us three useful methods: issubset(), issuperset(), isdisjoint()

# 1. issubset(): means that all items in one set are also found in another set.
python_students = {'Sherif', 'Ahmed', 'Malik', 'Idris'}
some_students = {'Sherif', 'Idris'}
print(some_students.issubset(python_students))

# 2. issuperset(): is basically the opposite directin.
print(python_students.issuperset(some_students))

# 3. isdisjoint(): This checks whether two sets have nothing in common.
python_students = {'Sherif', 'Ahmed', 'Malik'}
design_students = {'Fatima', 'Ibrahim', 'John'}
print(python_students.isdisjoint(design_students))

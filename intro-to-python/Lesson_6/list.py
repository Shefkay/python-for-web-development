# What is a List:
# a list is a built-in data structure used to store multiple items in a sigle variable, is mutable(changeable), and ordered collectin of items. List are defined by placing values inside square brackest []. List can store duplicate values and hold multiple data types.

empty = []
number = [1,2,3,4]
fruit = ['apple', 'mango', 'cherry', 'orange']
mix_list = [1, 'mango', 2.4, True]
# print(type(number))
# print(type(fruit))


student1 = 'Ahmed'
student2 = 'Malik'
student3 = 'Faaizah'
student100 = ''

students = ['Ahmed', 'Malik', 'Faaizah', 'Hassan', 'Toheeb']
# print(students)

# Access list item
# List items are indexed and you can access them by referring to the index number
# Positve indexing: means start at the front
# print(students[0])
# Negative indexing: means start from the end
# print(students[-4])

# Range of Indexes or Slicing
# print(students[0:3])
# print(students[1:3])
# print(students[1:5])
# print(students[1:])
# print(students[0:4])
# print(students[:4])

# negative slicing
# print(students[-4:-1])

# check if item exists
# if 'Malik' in students:
  # print('Yes, Malik is in the student lists')

# len() function
# print(len(students))


# Changing list items or modifying list items
# To change the value of a specific item, we refer to the index number
students[0] = 'Mubarak'
# print(students)

fruits = ['blueberry', 'Orange', 'apple']
# print(fruits)
fruits[1] = 'cherry'
# print(fruits)
# print(fruits[0:2])
fruits[0:2] = ['mango', 'banana']
# print(len(fruits))

# Add List items
# to add an item to the end of the list, we use the append() method.
# print(fruits)
fruits.append('orange')
# fruits.append('blueberry')
# print(fruits)

# to insert a list item at a specified index, we use the insert() method
fruits.insert(1, 'blueberry')
# print(fruits)


# Extend List
# To append elements from another list to the current list, we use the extend() methond.
fruit1 = ['mango', 'cherry', 'papaya', 'apple']
fruit2 = ['banana', 'pineaple', 'apple']
fruit1.extend(fruit2)
# print(fruit1)

# Remove method
# The remove() method removes the specified item.
# If there are more than one item or value with the specified value, the remove() method removes the first occurrence
fruit1.remove('apple')
# print(fruit1)

# The pop() method remves the scpecified index
fruit1.pop()
fruit1.pop(2)
# print(fruit1)

# The del keyword also removes the specified index.
del fruit1[0]
# print(fruit1)

# The clear() method empties the list. The list still remains, but it has no content.
fruit1.clear()
# print(fruit1)


username = 'Toheeb'
registered_users = ['Ahmed', 'Malik', 'Faaizah']
# print('Ahmed' in students)
if username in registered_users:
  print('Username already exists')
else:
  print('Username available')



# Looping Through a List
# We can loop through the list items by using a for loop
# students = ['Ahmed', 'Malik', 'Faaizah']
# for student in students:
#   print(student)

# print()
# print(students[0])
# print(students[1])
# print(students[2])

# List and Condition
# you can combine list, loops and condition
scores = [45,78,92,35,64]

# for score in scores:
#   if score >= 50:
#     print(f'Pass: {score}')
#   else:
#     print(f'Fail: {score}')

# Findng the Highest and Lowest values
print()
highest_score = max(scores)
lowest_score = min(scores)
# print(highest_score)
# print(lowest_score)

# you can also calculate the total value using the sum() function
total_score = sum(scores)
# print(total_score)

# add average
average_score = total_score / len(scores)
# print(average_score)


# sorting List .sort() method
scores = [45,78,92,35,64]
scores.sort() # ascending order
# print(scores)
scores.sort(reverse=True) # descending order
# print(scores)

# Practical Example of Student Score
scores = [45,78,92,35,64]
total = sum(scores)
average = total / len(scores)
# print(f'Total: {total}')
# print(f'Average: {average}')
# print(f'Highest: {max(scores)}')
# print(f'Lowest: {min(scores)}')


# Practical web example Product List
products = ['Laptop', 'Phone', 'Tablet', 'Keyboard']
# for product in products:
  # print(f'Product: {product}')

print()

# List of Prices
prices = [500000, 300000, 200000, 50000]
total = sum(prices)
# print(f'Total value: ${total:,}')   


# The list() constructor
standard_list = [12,34]
print(type(standard_list))

thislist = list(('Apple', 'mango')) # list constructor
print(type(thislist))
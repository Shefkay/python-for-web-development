# Dictinary is a built-in data structure that stores collections of data in key-value pairs
# A dictinary is a collecton which is ordered, changeable and do not allow duplicates
# A dictionary stores data in key-value pairs, dict

thisdict = {
  'brand': 'Ford',
  'model': 'Mustang',
  'year': 1964
}
# print(thisdict)

user = {
  'name': 'Faaizah',
  'age': 18,
  'course': 'Python',
  'course': 'js',
  'isStudent': True,
  'colors': ['red', 'white', 'blue']
}

# print(user)
# print(len(user))

product = {'the': 'is'}
# print(type(product))

# The dict() constructor
user = dict(name = 'Faaizah', age = 15)
# print(user)


# Accessing values in dictinary
user = {
  'name': 'Faaizah',
  'age': 18,
  'course': 'Python',
  'course': 'js',
  'isStudent': True,
  'colors': ('red', 'white', 'blue')
}
# print(user['name'])
# print(user['colors'][0])

# there is also a method called get() that will give you same result
# print(user.get('age'))

# The keys() method will return a list of all the keys in the dictinary
# print(user.keys())

# The values() method will return a list of all the values in the dictionary
# print(user.values())

x = user.values()
user['age'] = 20
# print(x)

# The items() method will return each item in a dictionary, as tuples in a list
# print(user.items())


# Adding and Updating data in dictionary
student = {
  'name': 'John',
  'age': 23,
  'course': 'Python'
}

# print(student)
# Adding a new key
student['level'] = 'Beginner'
# print(student)

# Updating an existing value
student['age'] = 18
# The update() method will update the dictionary with the items from the given argument. The argument must be a dictinary, or an iterable object with key:value pairs
student.update({'name':'Ahmed'})
# print(student)

# Important rule
# If the key already exists, python updates the value.
# If the key doesn't exist, python creates a new key-value pair
student['email'] = 'john@gmail.com'


# Removing items from dictionary
# there are several methods to remove items from a dictionary
# pop() removes a key and its value
student.pop('level')
# print(student)

# The popitem() method removes the last inserted item
student.popitem()
# print(student)

# The del keyword removes the item with the specified key name
del student['age']
# print(student)


# clear() removes everthng from the dictionary
student.clear()
# print(student)


# Checking if a key Exists in dictionary
# This is very important in  web developent
student = {
  'name': 'John',
  'age': 23,
  'course': 'Python'
}

# we can check whether a key exists using in.
# print('name' in student)
# print('level' in student)

# Checking before accessing: this can prevent error.
# print(student['isActive'])

# if 'isActive' in student:
#   print(student['isActive'])
# else:
#   print('Not active ')


# keys()
# values()
# items()

# Looping through a dictionary
users = {
  'username': 'shefkay',
  'email': 'sherif@gmaiil.com',
  'role': 'faculty'
}

# print(users)
# When looping through a dictionary, the return value are the keys of the dicionary, but there are methods to return the values as well.

# print all the names in the dictionary, one by one,
# for user in users:
#   print(user)

# print()
# print all values in the dictionary, one by one
# for user in users:
#   print(users[user])

# print()
# you can also use the values() method to return values of a dictionary
# for user in users.values():
#   print(user)

# print()
# you cal use the keys() method to return the keys of a dictionary 
# for user in users.keys():
#   print(user)

# print()
# Loop through both keys and values, by using the items() method
# for keys, values in users.items():
#   print(keys, values)


# Nested Dictionaries
# A dictionary can contain another dictionary, is called a nested dictinary

students = {
  'student1': {
    'name': 'John',
    'age': 23,
    'course': 'Python'
  },
  'student2':{
    'name': 'Ahemd',
    'age': 22,
    'course': 'Java'
  }
}

# print(students)
# print()
# print(students['student2'])
# print()
# print(students['student2']['name'])


student = {
  'name': 'John',
  'age': 23,
  'course': {
    'name': 'Pythn Web Development',
    'level': 'Beginner'
  }
}

# print(student)
# print()
# print(student['name'])
# print(student['course']['name'])


# Loop through nested dictionaries
for key, value in students.items():
  print(key, value)



# List of dictionarie
# we are going to combine list + dictionary, this is extremely useful in web development
student1 = {}
student2 = {}
student3 = {}
# we can put the dictinary inside a list

students = [
  {
    'name': 'Ahmed',
    'age': 26,
    'course': 'Python'
  },
  {
    'name': 'Faaizah',
    'age': 15,
    'course': 'JavaScript'
  },
  {
    'name': 'Toheeb',
    'age': 22,
    'course': 'ReactJS'
  }
]
print(students)
print(students[0])
print(students[1]['name'])


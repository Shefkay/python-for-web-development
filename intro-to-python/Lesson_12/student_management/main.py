# Creating a directry with os.mkdir()

import os
os.makedirs("students", exist_ok=True)

# Checking whether a directory exist
if os.path.isdir('students'):
  print('students folder exists')
else:
  print('studnets folder does not exist')

# Creating a file inside a folder
os.makedirs('students', exist_ok=True)
with open('students/student.txt', 'w') as file:
  file.write('Name: Sherif\n')
  file.write('Course: Python Web Development\n')

# understanding os.path.join()
file_path = os.path.join('students', 'student.txt')
print(file_path)
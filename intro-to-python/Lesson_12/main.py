# file = open('student.txt', 'w')
# file.write('Name: Faaizah\n')
# file.write('Course: Pythn Web development\n')

# file.close()

# or

# Opening and write
with open('student.txt', 'w') as file:
  file.write('Name: Faaizah\n')
  file.write('Course: Pythn Web development\n')
  file.write('Level: Expert\n')
  file.write('\n')


# Readng a File
with open('student.txt', 'r') as file:
  content = file.read()
  print(content)

# Read one line at a time
with open('student.txt', 'r') as file:
  for line in file:
    print(line, end='')



# Appending to a File (a)
with open('student.txt', 'a') as file:
  file.write('Name: Ahmed\n')



# reading files with readline() and readlines()
# readline(): read one line
with open('student.txt', 'r') as file:
  first_line = file.readline()
  second_line = file.readline()
  print(first_line)
  print(second_line)


# readlines(): read all lines into a list
with open('student.txt', 'r') as file:
  lines = file.readlines()
  print(lines)

for line in lines:
  print(line.strip())



# file Modes (r+, w+, a+)
# These modes allow you to perform combinationas of coding and writing.

# r+   read and write an existing file
# w+   write and read; replaces existing contents
# a+   append and read; preserves existing contents

# r+ Read and Write
# with open('student.txt', 'r+') as file:
#   content = file.read()
#   print(content)

# you can also write to the file using r+.


# w+ Write and Read
# with open('student.txt', 'w+') as file:
#   file.write('Name: David\n')
#   file.seek(0)

#   content = file.read()
#   print(content)


# a+ Append and Read
# with open('student.txt', 'a+') as file:
#   file.write('Name: Victor\n')
#   file.seek(0)

#   content = file.read()
#   print(content)


# File Pointers and seek()

# with open('student.txt', 'r') as file:
#   content = file.read(8)

#   print(content)
#   print(file.tell())


# with open('student.txt', 'r') as file:
#   file.seek(0)

#   content = file.read()
#   print(content)


# with open('student.txt', 'r') as file:
#   first_read = file.read()
#   print('First reading')
#   print(first_read)

#   file.seek(0)

#   second_read = file.read()
#   print('Second reading')
#   print(second_read)



# Checking wether a File Exists
import os
# uses os.path.exists()
if os.path.exists('student.txt'):
  print('file exists!')
else:
  print('File does not exist!')



if os.path.exists('student.txt'):
  with open('student.txt', 'r') as file:
    content = file.read()
    print(content)
else:
  print('Student file not found')



# Working with Directories and File Paths
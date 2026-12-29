# When building web application, your program will work with files such as configuration files, uploaded documents, reports, and stored records.
# Sometimes things go wrong:
# - A file doesn't exist.
# - You don't have permission to access a file.
# - A file path is incorrect.
# - An unexpected error occurs.

# Python provides try and except to handle these situations without unnecessarily crashing your program.

# try:
  # code that might produce an error
# except:
  # code that handles the error


# try:
#   print(x)
# except:
#   print('An exception occurred')



# try:
#   with open('student.txt', 'r') as file:
#     content = file.read()
#     print(content)
# except FileNotFoundError:
#   print('Error: Student report does not exist')


# FileNotFoundError: The requested file cannot be found
# PermissionError: You don't have permission to access the file
# IsADirectoryError: You tried to open a directory as a file.



# Handling multiple error
# try:
#   with open('sstudent.txt', 'r') as file:
#     content = file.read()
#     print(content)
# except FileNotFoundError:
#   print('Student file was not found!')
# except PermissionError:
#   print("You don't have permission to access this file")
# except IsADirectoryError:
#   print('You provided a folder instead of a file!')



# Using else and finally: Python also provide else and finally
# try:
#   with open('student.txt', 'r') as file:
#     content = file.read()
# except FileNotFoundError:
#   print('File not found')
# else:
#   print('File opened successfully!')
#   print(content)
# finally:
#   print('File operatin completed.')



# Student record reaer
import os

# file_path = os.path.join('students', 'student.txt')
# # print(file_path)

# try:
#   with open(file_path, 'r') as file:
#     students = file.read()
# except FileNotFoundError:
#   print('Student records not found')
# else:
#   print('Student records loaded successfully!\n')
#   print(students)
# finally:
#   print('\nStudent record operation completed.')


# Deleting files and directories
# In backend development, you many need to delete files such as temporary documents, outdated reports, or unwanted user uploads.
# Python provide different methods for deleting files and folder.
# Important: Deletion can permanelty remove data, so always chech what you're deleting.

# Deleting a file with os.remove()
# if os.path.exists('student.txt'):
#   os.remove('student.txt')
#   print('Student file deleted successfuly!')
# else:
#   print('Student file does not exist!')


# Deleting an empty directory with os.rmdir()
# if os.path.exists('students'):
#   os.rmdir('students')
#   print('Students folder deleted!')
# else:
#   print('Student folder does not exist!')


# Deleting a directory containing files
# Python provides us shutil.rmtree() to delete a directory and everything inside it.
# import shutil
# folder_name = 'students'

# if os.path.isdir(folder_name):
#   shutil.rmtree(folder_name)
#   print('Students folder and its contents deleted!')
# else:
#   print('Student folder does not exist!')



# Delete a student record
file_path = os.path.join('student', 'student.txt')

try:
  if os.path.isfile(file_path):
    os.remove(file_path)
    print('Student record deleted successfully')
  else:
    print('Student record not found')
except PermissionError:
  print("You don't have persmission to delete this file")
finally:
  print('Deletion operation completed.')
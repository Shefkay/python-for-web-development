# File handling is an important part of any web applicaton.
# python has several functins for creating, reading, updating, and deleting files.

# file handling is how to store data in variables.

# File Handling
# the key function for working with fles in Python is the open() functiontion
# The open() function takes two parameters; filename, and mode.

# There are four different methodds (modes) for opening a file:

# 'r' - Read - Default value. Opens a file for reading, error if the file does not exist
# 'a' - Append - Opens a file for appending, creates the files if it does not exist
# 'w' - Create - Creates the specified file, returns an errr if the file exist


student_name = 'Faaizah'
student_course = 'Python Web Development'

print(student_name)
print(student_course)

"""
This works, but there is a problem: when your program stps, these variables do not automatically save their data for the next time you run the program.

Imagine you're building a student regitration system. You want to save studnet's names so that when you close the program and open it again, their information is still available.

That's where file handling comes in!
File handling allows python to work with files on your computer, such as .txt, .csv, and other file types.

Four main file operations
open:
Open a file so python can work withit

Read (r):
get informatiin stored in a fle

Write (w):
write information to a file. be careful: this mode replaces existing file contents

Append (a):
Add new informatin to the end of a file without replacng exisitng file contents.
"""
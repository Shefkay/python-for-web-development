from utils.utils import greet_user, calculate_total
from utils.students import greet_student

message = greet_user('Faaizah')
total = calculate_total(5000, 3)

print(message)
print(f'Total: #{total}')

name = greet_student('Ahmed')
print(name)
file = open ('youtube.txt', 'w')

try:
    file.write('chai our code')
finally:
    file.close()

with open('yputub.txt', 'w') as file:
    
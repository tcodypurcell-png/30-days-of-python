print('Purpose, what purpose have I other than to treat others fairly and strive to become the best version of myself possible.')
letter = 'P'           #A string could be a single character or a bunch of texts
print(letter)          # P
print(len(letter))     # 1
greeting = 'Hello, Cody!'       # A string could be made using a single or double quote, "Hello, Cody!"
print (greeting)
print(len(greeting))      # 12
sentence = "I hope you are enjoying 30 days of python challenge!"
print(sentence)


multiline_string = '''I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python.'''
print(multiline_string)

# Another way of doing a multiline string
another_multiline_string = """ I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(another_multiline_string)

first_name = 'Cody'
last_name = 'Purcell'
space = ' '
full_name = first_name + space + last_name
print(full_name)
# Checking the length of a string using len() built-in function
print(len(first_name)) # 4
print(len(last_name)) # 7
print(len(full_name)) # 12

print('I hope everyone is enjoying the python challenge. \nAre you?')   #Line break
print('Days\tTopics\tExercises')  # Adding tab space (a tab space is equal to 8 spaces)
print('Day 1\t5\t5')
print('Day2\t6\t20')
print('Day 3\t5\t300')
print('Day 4\t1\t35')
print('This is a backslash symbol (\\)') # To write a backslash, we need to use two backslashes
print('In every programming language it starts with \"Hello, World!\"') # to write a double quote inside a single quote

#Strings only
first_name = 'Cody'
last_name = 'Purcell'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

#Strings and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) # 2 refers the 2

python_libraries = ['Django', 'Flask', 'Numpy', 'pandas', 'Matplotlib']
formated_string = 'The following are python libraries:%s' % (python_libraries)
print(formated_string)

#This below version was introduced in Python version 3.
first_name = 'Cody'
last_name = 'Purcell'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)
a = 4
b =3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b)) # Limits it to two digits after decimal
print('{} % {} = {}'.format(a, b, a % b))
print('{} // () = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))


#Strings and Numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of a circle with a radius {} is {:.2f}.'.format(radius, area) # 2 digits after decimal
print(formated_string)
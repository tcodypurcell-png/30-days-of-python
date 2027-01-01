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



a = 4
b = 3
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')


langugae = 'Python'
a,b,c,d,e,f = language # unpacking sequence characters into variables
print(a) # P
print(b) # y
print(c) # t
print(d) # h
print(e) # o
print(f) # n

Language = 'Python'
first_letter = language[0]
print(first_letter)
second_letter = language[1]
print(second_letter)
last_index =len(language) - 1
last_letter = language[last_index]
print(last_letter)

language = 'Python'
last_letter = language[-1]
print(last_letter) # n
second_last = language[-2]
print(second_last) # o

language = 'Python'
first_three = language[0:3] # starts at zero index and up to 3 but not include 3
print(first_three) #Pyt
last_three = language[3:6]
print(last_three) # hon
# Another way
last_three = language[-3:]
print(last_three)   # hon
last_three = language[3:]
print(last_three)   # hon

# We can reverse a sting using this method

greeting = 'Hellow, World!'
print(greeting[::-1])
greeting_two = 'Hellow my name is Cody and I am a twenty four year old software engineer!'
print(greeting_two[::-1])

#Skipping characters while slicing
language = 'Python'
pto = language[0:6:2]
print(pto)

challenge = 'thirty days of python'
print(challenge.capitalize())

challenge_two = 'we ride at dawn'
print(challenge_two.capitalize())

challenge_three = 'lamp to our feet'
print(challenge_three.capitalize())



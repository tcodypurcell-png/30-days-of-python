#Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
first = 'Thirty'
second = 'days'
third = 'of'
four = 'Python!'
full = first + ' ' + second + ' ' + third + ' ' + four
print(full)

# Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
first_word = 'Coding'
second_word = 'for'
third_word = 'all!'
full = first_word + ' ' + second_word + ' ' + third_word
print(full)

#Declare a variable named company and assign it to an initial value "Coding For All".
company = 'Coding For All'

#Print the variable company using print().
print(company)

# Print the length of the company string using len() method and print().
print(len(company))

# Change all the characters to uppercase letters using upper() method.
print(company.upper())

#Change all the characters to lowercase letters using lower() method.
print(company.lower())

#Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
print(company.capitalize())
print(company.title())
print(company.swapcase())

# Cut(slice) out the first word of Coding For All string.
company = 'Coding For All'
word = 'Coding'
start = company.find(word)
end = start + len(word)

print(company[start:end])

#Replace the word coding in the string 'Coding For All' to Python.
company = 'Coding For All'
print(company.replace('Coding', 'Python'))

#Split the string 'Coding For All' using space as the separator (split()) .
company = 'Coding For All'
print(company.split())

#What is the character at index 0 in the string Coding For All.
print(company[0])
#Make the following using string formatting methods:
a = 8
b = 6

print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')
print(f'{a} % {b} = {a % b}')
print(f'{a} // {b} = {a // b}')
print(f'{a} ** {b} = {a ** b}')
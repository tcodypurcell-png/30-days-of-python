Age = 24
Height = 5.8
z = 3 +4j
print(z)


# Area of a triangle (area = 0.5 x b x h)
base = float(input('Enter base: '))
height = float(input('Enter height: '))
area_of_the_triangle = 0.5 * base * height
print('The area of the triangle is', area_of_the_triangle)

# Perimeter of a triangle (perimeter = a + b + c)
a = float(input('Enter side a: '))
b = float(input('Enter side b: '))
c = float(input('Enter side c: '))
perimeter = a + b + c
print('The perimeter of the triangle is', perimeter)

# Area of a rectangle (area = length x width) and Perimeter (perimeter = 2 x (length + width))
length = float(input('Enter length: '))
width = float(input('Enter width: '))
area_of_rectangle = length * width
area = area_of_rectangle
print('The area of the rectangle is', area)
perimeter_of_rectangle = 2 * (length + width)
print('The perimeter of the rectangle is', perimeter_of_rectangle)

# The area of a circle (area = pi x r x r) and circumference (c = 2 x pi x r) where pi is 3.14
radius = float(input('Enter radius: '))
area_of_circle = 3.14 * radius * radius
print('The area of the circle is', area_of_circle)
circumference_of_circle = 2 * 3.14 * radius
print('The circumference of the circle is', circumference_of_circle)

# Slope, x-intercept and y-intercept of y = 2x - 2
m = 2
b = -2

slope_8 = m
y_intercept = m * 0 + b      # x = 0
x_intercept = -b / m         # y = 0, so 0 = mx + b -> x = -b/m
print('Slope:', slope_8)
print('Y-intercept: (0,', y_intercept, ')')
print('X-intercept: (', x_intercept, ', 0)')

x1, y1 = 2, 2
x2, y2 = 6, 10
slope = (y2 - y1) / (x2 - x1)
print('Slope: ', slope)

distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print('Euclidean distance:', distance)

# Calculate the value of y (y = x^2 + 6x + 9)
# Try different x values to find where y is 0
x = 1
y = x ** 2 + 6 * x + 9
print('x =', x, 'y =', y)

# FInd the length of the strings python and dragon and make a falsy comparison statment
print(len('python'))
print(len('dragon'))
print('python' == 'dragon')   #False

#Use and operator to check if 'on' is found in both 'python' and 'dragon'
print('on' in 'python' and 'on' in 'dragon')

# Use in operator to check if 'jargon' is in the sentence
sentence = 'I hope this course is not full of jargon.'
print('jargon' in sentence)

# length of the text python and convert the value to float and convert it to string
print(len('python'))
print(float(len('python')))
print(str(len('python')))

# Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hour = float(input('Enter hours: '))
rate = float(input('Enter rate per hour: '))
pay = hour * rate
print('The pay of the person is', pay)

#Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
years = int(input('Enter number of years you have lived: '))
seconds = years * 365 * 24 * 60 * 60
print('The number of seconds a person can live is', seconds)

# Display the powers table
print(1, 1**0, 1**1, 1**2, 1**3)
print(2, 2**0, 2**1, 2**2, 2**3)
print(3, 3**0, 3**1, 3**2, 3**3)
print(4, 4**0, 4**1, 4**2, 4**3)
print(5, 5**0, 5**1, 5**2, 5**3)
# We are importing a module that we need ti be able to generate random numbers
import random

#We are creating a random number between 1 and 100
#and assigning it to randomNumber
randomNumber = random.randrange(1, 100)

#We are creating a variable numberOfGuesses and assigning it to 1 for the first guess.
numberOfGuesses = 1

#We are asking the user to enter a value
guess = int(input('Guess a number between 1 to 100: '))

#Here is the start to our loop that will keep running as long asthe guess is not 
# the same as the randomNumber
while guess != randomNumber:
    numberOfGuesses += 1 #This increment the numberOfGuesses by 1 each time the loop runs
    if guess > randomNumber:
        print(guess, 'is too high. Try again!')
        guess = int(input('Guess a lower number: '))
    elif guess < randomNumber: #If the guess is lesser than the random number
        print(guess, 'is too low. Try again!')
        guess = int(input('Guess a higher number: '))
    else: #If the guess is the same (since we've checked both ranges already)
        print('You got it!')

#Once the guess is equal to the randomNumber, we can print this line.
print('You guessed correctly after only', numberOfGuesses, 'guesses!')


#Here is an algorithm to successfully guess the number within 7 guesses
#Guess a number between 1 and 100: 50
#50 is too high.
#Guess a lower number: 25
#25 is too high.
#Guess a lower number: 12
#12 is too high.
#Guess a number lower: 6
#6 is too high.
#Guess a number lower: 3
#3 is too low.
#Guess a higher number: 5
#5 is too high.
#Guess a lower number: 4
#You guessed correctly 7 guesses!

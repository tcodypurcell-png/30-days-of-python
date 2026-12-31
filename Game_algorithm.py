#We are importing a module that we need t be able to generate random numbers
import random

#We are creating a random number between 1 and 100
randomNumber = random.randrange(1,100)

#We are creating the variable numberOfGuesses
numberOfGuesses = 1


#We are setting the lowerlimit of guesses to 1 and upper to 100
lowerLimit= 1
upperLimit = 100


#We are setting the AI to guess the middle number between the lower and upper limit
guess = int((lowerLimit + upperLimit)/2)
print('AI guesses ',guess)

#Here is the start to our loop that will keep running as long as the guess is not 
#the same as the randomNumber
while guess != randomNumber:
    numberOfGuesses += 1
    if guess > randomNumber:
        print(guess, 'is too high.')
        upperLimit = guess
        guess = int((lowerLimit + upperLimit)/2)
        print('AI guesses ', guess)
    elif guess < randomNumber:
        print(guess, 'is too low, try again!')
        lowerLimit = guess
        guess = int((lowerLimit + upperLimit)/2)
        print('AI guesses ', guess)

print('AI got it!')
print('AI guessed correctly after only ', numberOfGuesses, 'guesses!')

import random
import time


number=random.randit(1, 100)

def intro():
    print("May I ask you for your name?")

    global name
    name = input()
    print(name + ", we are going to play a game. I am thinking of a number between 1 and 100")
    if(number%2==0):
        x='even'
    else:
        x='odd'
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead. Guess!")

def pick():
    guessesTaken = 0


    while guessesTaken < 6:
        time.sleep(.25)

        enter=input("Guess: ")


        try:


            guess = int(enter)

            if guess<=100 and guess>=1:
                guessesTaken=guessesTaken+1
                if guessesTaken<6:
                    if guess<number:
                        print("The guess of the number that you have entered is too low")
                    if guess>number:
                        print("The guess of the number you have entered is too high")
                    if guess != number:
                        time.sleep(.5)
                        print("Try Again#!")


                    if guess==number:
                        break


            if guess>100 or guess<1:
                print("Silly Goose! Use your brain man#!")
                time.sleep(.25)
                print("Please enter a number between 1 and 100")

        except:
            print("I don't think that "+enter+" is a number, Sorry idiot#!")

    if guess == number:
         guessesTaken = str(guessesTaken)
         print('Good Job idiot, {}#! YOu guessed my easy peasy number in so many guesses {}'
               .format(name, guessesTaken))
    if guess != number:
        print('Nope. the Number I was thinking of was ' + str(number))

playagian="yes"
while playagian=="yes" or playagian=="y" or playagian=="Yes":
    intro()
    pick()
    print("Do you want to play again?")
    playagian=input()             
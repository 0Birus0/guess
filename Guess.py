import random

numberList = [1,2,3,4,5,6,7,8,9,10]


guessnum = random.choice(numberList)

useryesorno = input("Would you like to play a game?")
inputs = useryesorno.capitalize()



if inputs == "Yes":
    print("Guess the number now") 
    waiting=int(input(""))
    
else:
    print("Quit\n")

while waiting != guessnum:
    if waiting > guessnum:
        print("To High")
    elif waiting < guessnum:
        print("Too Low")
    waiting = int(input(""))

if waiting == guessnum:
    print("Good Job")

   




    








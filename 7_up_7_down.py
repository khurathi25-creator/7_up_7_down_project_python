import random
def roll_dice():
    dice1=random.randint(1,6)
    dice2=random.randint(1,6)
    total=dice1+dice2
    return dice1,dice2,total

def play_7up_7down():
    print("welcome to 7 up 7 down")
    print("rules:")
    print("calculate the total of two dice and calculate if it is 7 up or down")
    print("check if your answer is correct")

    guess=input("write your final answer in (up,down,exact):").strip().lower()
    if guess not in("up","down","exact"):
        print("invalid input! please choose from above options")
        return

    dice1, dice2, total=roll_dice()
    print(f"\n the dice rolls are:{dice1} and {dice2}, total={total}.")

    if total > 7 and guess == "up":
        print("You guessed right! It's 7 Up!")
    elif total < 7 and guess == "down":
        print("You guessed right! It's 7 Down!")
    elif total == 7 and guess == "exact":
        print("You guessed right! It's exactly 7!")
    else:
        print("better luck next time")

    play_again=input("do you want to play again")
    if play_again=="yes":
        play_7up_7down()
    else:
        print("thanks for playing")


play_7up_7down()


#steps:roll dice,rules,input answer,check answer,play again

    

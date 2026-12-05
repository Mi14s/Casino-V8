import random
from account import ask_for_bet

def play_rps(balance):
    bet = ask_for_bet(balance)
    print("r - Rock")
    print("p - Paper")
    print("s - Scissors")
    while True:
            rpschoice = input("Enter your pick here: ").lower().strip()
            if rpschoice != "r" and rpschoice != "p" and rpschoice != "s":
                 print("Please enter r p or s!")
                 continue
            computerchoice = random.randint(1, 3) 
            options = {1: "rock", 2: "paper", 3: "scissors"}
            computerchoice = options[computerchoice]
            print("The dealer picked " + (computerchoice))
            computerchoice = computerchoice[0]
            if rpschoice == computerchoice:
                print("TIE")
                return balance
            elif (rpschoice == "r" and computerchoice == "s") or (rpschoice == "p" and computerchoice == "r") or (rpschoice == "s" and computerchoice == "p"):
                print("YOU WIN")
                return balance + bet
            else:
                print("YOU LOSE")
                return balance - bet
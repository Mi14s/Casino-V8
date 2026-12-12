import time
import random
from account import ask_for_bet
def play_higher_lower(balance):
    bet = ask_for_bet(balance, "2")
    while True:
        cardseed=(random.randint(2,12))
        if cardseed >= 11 or cardseed == 1:
            if cardseed == 11:
                displaycard = "J"
                cardseed = 11
            elif cardseed == 12:
                displaycard = "Q"
                cardseed = 12
            elif cardseed == 1:
                displaycard = "A"
                cardseed = 1
            else:
                displaycard = "K"
                cardseed = 13
        else:
                displaycard = str(cardseed)
        suit = random.randint(1, 4)
        if suit == 1:
            suit = "♤"
        elif suit == 2:
            suit = "♡"
        elif suit == 3:
            suit = "♢"
        elif suit == 4:
            suit = "♧"
        displaycard += suit
        higherlower = ""
        while higherlower != "h" and higherlower != "l":
            print("\033[2J\033[3J\033[H", end="")
            print(" -------------------------------- ") 
            print("|      WELCOME TO CASINO-V8      |")
            print("|           by mi14s             |")
            print("|   --------------------------   |")
            print("|  |     Higher or Lower!     |  |")
            print("|   --------------------------   |")
            print("|                                |")
            print("|             ------             |")
            print("|            |  "+displaycard+"  |            |")
            print("|             ------             |")
            print("|                                |")
            print("|           h - Higher           |")
            print("|                                |")
            print("|           l -  Lower           |")
            print("|                                |")
            print("|      Pick if the next card     |")
            print("|     will be higher or lower    |")
            print("|                                |")
            print("|       Enter your choice:       |")
            print("|                                |")
            print("|                                |")
            print(" -------------------------------- ")
            print("\033[4A", end="")
            higherlower = input("\r|       Enter your choice: ").strip().lower()
            print("\033[3B", end="")
            if higherlower != "h" and higherlower != "l":
                print("\033[2J\033[3J\033[H", end="")
                print(" -------------------------------- ") 
                print("|      WELCOME TO CASINO-V8      |")
                print("|           by mi14s             |")
                print("|   --------------------------   |")
                print("|  |     Higher or Lower!     |  |")
                print("|   --------------------------   |")
                print("|                                |")
                print("|             ------             |")
                print("|            |  "+displaycard+"  |            |")
                print("|             ------             |")
                print("|                                |")
                print("|           h - Higher           |")
                print("|                                |")
                print("|           l -  Lower           |")
                print("|                                |")
                print("|      Pick if the next card     |")
                print("|     will be higher or lower    |")
                print("|                                |")
                print("|             ERROR              |")
                print("|      Please enter h or l       |")
                print("|                                |")
                print(" -------------------------------- ")
                time.sleep(1)
        cardseed2 = cardseed
        while cardseed2 == cardseed:
            cardseed2=(random.randint(1,13))
            if cardseed2 >= 11 or cardseed2 == 1:
                if cardseed2 == 11:
                    displaycard2 = "J"
                    cardseed2 = 11
                elif cardseed2 == 1:
                    displaycard2 = "A"
                    cardseed2 = 1
                elif cardseed2 == 12:
                    displaycard2 = "Q"
                    cardseed2 = 12
                else:
                    displaycard2 = "K"
                    cardseed2 = 13
            else:
                    displaycard2 = str(cardseed2)
        suit2 = random.randint(1, 4)
        if suit2 == 1:
            suit2 = "♤"
        elif suit2 == 2:
            suit2 = "♡"
        elif suit2 == 3:
            suit2 = "♢"
        elif suit2 == 4:
            suit2 = "♧"
        displaycard2 += suit2
        print("\033[2J\033[3J\033[H", end="")
        print(" -------------------------------- ") 
        print("|      WELCOME TO CASINO-V8      |")
        print("|           by mi14s             |")
        print("|   --------------------------   |")
        print("|  |     Higher or Lower!     |  |")
        print("|   --------------------------   |")
        print("|                                |")
        print("|             ------             |")
        print("|            |  "+displaycard+"  |            |")
        print("|             ------             |")
        print("|                                |")
        print("|                                |")
        print("|       The second card is:      |")
        print("|               "+displaycard2+"               |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print(" -------------------------------- ")
        time.sleep(1)
        multi = 0.325
        if cardseed2 > cardseed and higherlower == "h":
            print("\033[2J\033[3J\033[H", end="")
            print(" -------------------------------- ") 
            print("|      WELCOME TO CASINO-V8      |")
            print("|           by mi14s             |")
            print("|   --------------------------   |")
            print("|  |     Higher or Lower!     |  |")
            print("|   --------------------------   |")
            print("|                                |")
            print("|             ------             |")
            print("|            |  "+displaycard+"  |            |")
            print("|             ------             |")
            print("|                                |")
            print("|                                |")
            print("|       The second card is:      |")
            print("|               "+displaycard2+"               |")
            print("|                                |")
            print("|               YOU              |")
            print("|               WIN              |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print(" -------------------------------- ")
            time.sleep(1)
            bet = bet*multi
            bet = round(bet)
            balance += bet
            
        elif cardseed2 < cardseed and higherlower == "l":
            print("\033[2J\033[3J\033[H", end="")
            print(" -------------------------------- ") 
            print("|      WELCOME TO CASINO-V8      |")
            print("|           by mi14s             |")
            print("|   --------------------------   |")
            print("|  |     Higher or Lower!     |  |")
            print("|   --------------------------   |")
            print("|                                |")
            print("|             ------             |")
            print("|            |  "+displaycard+"  |            |")
            print("|             ------             |")
            print("|                                |")
            print("|                                |")
            print("|       The second card is:      |")
            print("|               "+displaycard2+"               |")
            print("|                                |")
            print("|               YOU              |")
            print("|               WIN              |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print(" -------------------------------- ")
            time.sleep(1)
            bet = bet*multi
            bet = round(bet)
            balance += bet
        else:
            print("\033[2J\033[3J\033[H", end="")
            print(" -------------------------------- ") 
            print("|      WELCOME TO CASINO-V8      |")
            print("|           by mi14s             |")
            print("|   --------------------------   |")
            print("|  |     Higher or Lower!     |  |")
            print("|   --------------------------   |")
            print("|                                |")
            print("|             ------             |")
            print("|            |  "+displaycard+"  |            |")
            print("|             ------             |")
            print("|                                |")
            print("|                                |")
            print("|       The second card is:      |")
            print("|               "+displaycard2+"               |")
            print("|                                |")
            print("|            YOU LOSE            |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print("|                                |")
            print(" -------------------------------- ")
            time.sleep(1)
            balance -= bet
        return balance

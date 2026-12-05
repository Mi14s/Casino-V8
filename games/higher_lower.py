import random
from account import ask_for_bet
def play_higher_lower(balance):
    bet = ask_for_bet(balance)
    while True:
        print("------------------------------------------")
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
        print("h = Higher")
        print("l - Lower")
        print("The first card is: " + displaycard + "   The value is: " + str(cardseed))
        higherlower = ""
        while higherlower != "h" and higherlower != "l":
            higherlower = input("Pick if the next card will be higher or lower!: ").strip().lower()
            if higherlower != "h" and higherlower != "l":
                print("Please enter h or l")
        print("------------------------------------------")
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
        print("The second card is: " + displaycard2 + "   The value is: " + str(cardseed2))
        multi = 0.35
        print("------------------------------------------")
        
        
        if cardseed2 > cardseed and higherlower == "h":
            print("YOU WIN!")
            bet = bet*multi
            bet = round(bet)
            balance += bet
            
        elif cardseed2 < cardseed and higherlower == "l":
            print("YOU WIN!")
            bet = bet*multi
            bet = round(bet)
            balance += bet
        else:
            print("YOU LOSE!")
            balance -= bet
        return balance

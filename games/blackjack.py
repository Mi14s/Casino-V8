import random
from account import ask_for_bet
from cards import make_deck
from cards import hand_value
def blackjack(balance, deck):
    bet = ask_for_bet(balance)
    wronginput = False
    while True:
        player = []
        player.append(deck.pop())
        player.append(deck.pop())
        dealer = []
        dealer.append(deck.pop())
        dealer.append(deck.pop())
        while True:
            playerprint = "Your Hand: "+ player[0]
            for i in range(len(player) - 1):
                i += 1
                playerprint += " - "
                playerprint += player[i]
            playerprint += ("   Total: " + str(hand_value(player)))
            dealerprint = "Dealer's Hand: " + dealer[0]
            for i in range(len(dealer) - 1):
                i += 1
                dealerprint += " - "
                dealerprint += dealer[i]
            dealerprint += ("   Total: " + str(hand_value(dealer)))
            print("---------------------")
            print(playerprint)
            print(" ")
            print(dealerprint)
            print(" ")
            if hand_value(player) == 21 or hand_value(dealer) == 21:
                if hand_value(player) == hand_value(dealer):
                    print("Tie!")
                    return balance
                else:
                    if hand_value(player)>hand_value(dealer):
                        print("You Win!")
                        return(balance + bet)
                    else:
                        print("You Lose!")
                        return(balance-bet)
            if hand_value(player) > 21 or hand_value(dealer) > 21:
                if hand_value(player) > 21:
                    print("BUST, You Lose")
                    return balance-bet
                if hand_value(dealer) > 21:
                    print("You Win!")
                    return(balance+bet)
            print("h - Hit    s - Stand")
            while True:
                if wronginput:
                    print("Please enter h or s!")
                    print(" ")
                    
                hs = input("Enter Your Choice: ")
                if hs == "h":
                    player.append(deck.pop())    
                    wronginput = False
                    break      
                elif hs == "s":            
                    dealer.append(deck.pop())
                    if hand_value(player) < hand_value(dealer) and hand_value(dealer) <= 21:
                        print("You Lose")
                        return(balance-bet)
                    wronginput = False
                    break
                else:
                    wronginput = True
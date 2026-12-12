import random
from account import ask_for_bet
from games.coin_flip import play_coin_flip
from games.higher_lower import play_higher_lower
from games.rps import play_rps
from cards import make_deck
from games.blackjack import blackjack

balance = 1000
while True:
    try:
        if len(deck) < 15:
            deck = make_deck()
    except NameError:
        deck = make_deck()
    print("---------------------") 
    print("WELCOME TO CASINO-V8")
    print("by mi14s")
    print("---------------------")
    print("1 - Coin Flip")
    print("2 - Higher Or Lower")
    print("3 - Rock Paper Scissors")
    print("4 - Mines")
    print("5 - Blackjack")
    print("q - Quit")
    print("---------------------")
    print("Your current balance is: $" + str(balance))
    print("---------------------")
    choice = input("Enter your game of choice here: ").strip().lower()
    if choice == "q":
        leavemessage = random.randint(1,4)
        print("---------------------")
        if leavemessage == 1:
            print("Goodbye!")
        if leavemessage == 2:
            print("See you later!")
        if leavemessage == 3:
            print("Bye!")
        if leavemessage == 4:
            print("See-ya!")
        print("---------------------")
        break
    elif choice == "1":
        balance = play_coin_flip(balance)
    elif choice == "2":
        balance = play_higher_lower(balance)
    elif choice == "3":
        balance = play_rps(balance)
    elif choice == "4":
        pass
    elif choice == "5":
        balance = blackjack(balance, deck)
    else:
        print("Thats not an option!")

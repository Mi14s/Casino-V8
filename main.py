import random
from account import ask_for_bet
from games.coin_flip import play_coin_flip
from games.higher_lower import play_higher_lower
from games.rps import play_rps
from cards import make_deck
from games.blackjack import blackjack
from games.work import work
import time

balance = 100
while True:
    print("\033[2J\033[3J\033[H", end="")
    try:
        if len(deck) < 15:
            deck = make_deck()
    except NameError:
        deck = make_deck()
    print(" -------------------------------- ") 
    print("|      WELCOME TO CASINO-V8      |")
    print("|           by mi14s             |")
    print("|   --------------------------   |")
    print("|  |      1 - Coin Flip       |  |")
    print("|  |   2 - Higher Or Lower    |  |")
    print("|  | 3 - Rock Paper Scissors  |  |")
    print("|  |        4 - Mines         |  |")
    print("|  |      5 - Blackjack       |  |")
    print("|  |        6 - Work          |  |")
    print("|   --------------------------   |")
    spaces = ""
    for i in range(5 - len(str(balance))):
        spaces += " "
    print("| Your current balance is: $" + str(balance) + spaces+"|")
    print("|   --------------------------   |")
    print("|  Enter your game of choice:    |")
    print("|                                |")
    print("|                                |")
    print("|                                |")
    print("|                                |")
    print("|                                |")
    print("|                                |")
    print("|                                |")
    print(" -------------------------------- ")
    print("\033[9A", end="")
    choice = input("\r|  Enter your game of choice: ").strip().lower()
    print("\033[8B", end="")
    if choice != "6" and balance == 0:
        print("\033[2J\033[3J\033[H", end="")
        print(" -------------------------------- ") 
        print("|      WELCOME TO CASINO-V8      |")
        print("|           by mi14s             |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |") 
        print("|                                |")
        print("|         You are on $0          |")
        print("|          Go to work            |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print(" -------------------------------- ")
        time.sleep(2)
    elif choice == "6":
        balance = work(balance)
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
        print("\033[2J\033[3J\033[H", end="")
        print(" -------------------------------- ") 
        print("|      WELCOME TO CASINO-V8      |")
        print("|           by mi14s             |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |") 
        print("|                                |")
        print("|     Please enter a number      |")
        print("|            1 to 5              |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print(" -------------------------------- ")
        time.sleep(1)
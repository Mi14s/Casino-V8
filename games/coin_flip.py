import random
from account import ask_for_bet
def play_coin_flip(balance):
    bet = ask_for_bet(balance)
    while True:
        print("h - Heads")
        print("t - Tails")
        headstails = (input("Pick Your side: ").lower().strip())
        if headstails == "h" or headstails == "t":
            coin = random.randint(1,2)
            if coin == 1 and headstails == "t":
                print("It landed on tails! You win!")
                return balance + bet
            elif coin == 2 and headstails == "h":
                print("It landed on heads! You win!")
                return balance + bet
            else:
                if coin == 1:
                    print("Tails! You lose!")
                else:
                    print("Heads! You lose")
                return balance - bet
        else:
            print("Please enter h or t to play!")
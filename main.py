import random
while True:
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
        print("Coming Soon!")
    elif choice == "2":
        print("Coming Soon!")
    elif choice == "3":
        print("Coming Soon!")
    elif choice == "4":
        print("Coming Soon!")
    elif choice == "5":
        print("Coming Soon!")
    else:
        print("Thats not an option!")

def ask_for_bet(balance):
    while True:
        bet = input("Please enter betting amount: ")
        try:
            if int(bet) > 0 and int(bet) <= balance:
                return int(bet)
            elif int(bet) > 0:
                print("This value exceeds you balance!")  
            elif int(bet) == 0:
                print("You cannot bet $0")
            else:
                print("You cannot bet negetives")
        except ValueError:
            print("Must enter a whole number!")  
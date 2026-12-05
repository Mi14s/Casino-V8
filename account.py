def ask_for_bet(balance):
    while True:
        bet = input("Please enter betting amount: ")
        try:
            if int(bet) > 0 and int(bet) <= balance:
                return int(bet)
            else:
                print("This value exceeds you balance!")  
        except ValueError:
            print("Must enter a whole number!")  
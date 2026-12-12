import time
def work(balance):
    earnt = 0
    while True:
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
        print("|    Press Enter to gain $1!     |")
        print("|                                |")
        print("|                                |")
        print("|        Money earnt: $" + str(earnt))
        print("|                                |")
        print("|                                |")
        print("|       Enter q to get back      |")
        print("|          to gambling           |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print("|                                |")
        print(" -------------------------------- ")
        print("\033[4A", end="")
        variablethatdoesntmatter = input("\r|               ")
        print("\033[3B", end="")
        if variablethatdoesntmatter == "q":
            return(balance+earnt)
        earnt+=1
        time.sleep(0.1)
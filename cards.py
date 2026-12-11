import random
def make_deck():
    cards = []
    for number in range(1, 14):
        if number == 1:
            number = "A"
        elif number == 11:
            number = "J"
        elif number == 12:
            number = "Q"
        elif number == 13:
            number = "K"
        cards.append(str(number)+"♧")
        cards.append(str(number)+"♢")
        cards.append(str(number)+"♡")
        cards.append(str(number)+"♤")
    random.shuffle(cards)
    return cards
if __name__ == "__main__":
    print(len(make_deck())) # should print 52 :)

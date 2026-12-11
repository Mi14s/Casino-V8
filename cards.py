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
def hand_value(hand):
    total = 0
    a = 0
    for i in hand:
        i = i.replace("♧", "").replace("♢", "").replace("♡", "").replace("♤", "")
        if i == "K" or i == "Q" or i == "J":
            total += 10
        elif i == "A":
            a += 1
        else:
            total += int(i)
    total += a
    if a > 0 and total + 10 <= 21:
        total += 10
    return(total)


if __name__ == "__main__":
    print(len(make_deck()))

# 🎰 Casino V8 by Mi14s

A casino you play in your terminal, with five games, a work mode for when you go broke, and a boxed-in ASCII screen that redraws every move.

This is an upgrade of my older casino project. It was coded fully by hand in Python, with no libraries apart from `random` and `time`.

## Gui:
```
 --------------------------------
|      WELCOME TO CASINO-V8      |
|           by mi14s             |
|   --------------------------   |
|  |      1 - Coin Flip       |  |
|  |   2 - Higher Or Lower    |  |
|  | 3 - Rock Paper Scissors  |  |
|  |        4 - Mines         |  |
|  |      5 - Blackjack       |  |
|  |        6 - Work          |  |
|   --------------------------   |
| Your current balance is: $100  |
|   --------------------------   |
|  Enter your game of choice:    |
 --------------------------------
```

## 🎲 The games

You start with **$100**. Pick a game, place a bet, and try not to lose it all.

| # | Game | How it works | Payout |
|---|------|--------------|--------|
| 1 | **Coin Flip** | Pick `h` (heads) or `t` (tails) | Win your bet |
| 2 | **Higher or Lower** | You see a card. Guess whether the next one is `h` (higher) or `l` (lower) | Win 32.5% of your bet |
| 3 | **Rock Paper Scissors** | Pick `r`, `p` or `s` against the dealer | Win your bet, ties give it back |
| 4 | **Mines** | 🚧 Coming soon | |
| 5 | **Blackjack** | Get to 21 without going bust (house rules below) | Win your bet, ties give it back |
| 6 | **Work** | Press Enter to earn $1 each time, then type `q` to go back | $1 a press |

###  Blackjack house rules

These aren't standard blackjack rules. They're the ones from my old casino:

- You and the dealer both get 2 cards, and **you can see both of the dealer's cards**.
- `h` (hit) gives you another card.
- `s` (stand) makes the **dealer draw one card**. If the dealer passes you without going bust, you lose. Otherwise you get to choose again.
- Whoever hits **21** first wins, and if you both have 21 it's a tie.
- Going over 21 is a bust and loses straight away. Thats for the dealer too.
- Aces count as 1 or 11, whichever helps. The deck gets used up as you play and is reshuffled when it runs low.

###  Broke?

If your balance hits $0, the casino sends you to **Work** to earn some money back.

##  How to run it

Runs **Python 3**.

```
git clone https://github.com/Mi14s/Casino-V8.git
cd Casino-V8
python main.py
```

On Windows you can use `py main.py` instead, or just **double-click `play.bat`**. That opens the game in its own Windows Terminal window, sized to fit.

##  Project layout

```
Casino-V8/
├── main.py           # main menu and game loop
├── account.py        # betting screen (checks your bet)
├── cards.py          # deck and blackjack hand value
├── play.bat          # Windows launcher
└── games/
    ├── coin_flip.py
    ├── higher_lower.py
    ├── rps.py
    ├── blackjack.py
    ├── work.py
    └── mines.py      # coming soon
```
---

Made by **Mi14s**. 😉
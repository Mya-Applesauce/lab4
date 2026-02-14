"""
lab4apapke-1
Ari Papke
gives you a hand of cards
02/09/26
"""

hand_size = int(input("How many cards do you want?"))
values = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
suits = ["Clubs", "Hearts", "Spades", "Diamonds"]



import random

hand = []


while len(hand) < hand_size:
    if hand_size > 52:
        print(f"That's too many cards!")
        break
    card = (f"{random.choice(values)} of {random.choice(suits)}")
    if card not in hand:
        hand.append(card)

else:
    print(hand)
    

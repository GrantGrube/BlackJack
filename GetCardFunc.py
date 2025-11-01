
import random


cards = {
    0: "Ace",
    1: "2",
    2: "3",
    3: "4",
    4: "5",
    5: "6",
    6: "7",
    7: "8",
    8: "9",
    9: "10",
    10: "Jack",
    11: "Queen",
    12: "King"
}


suits = ["Spades", "Diamonds", "Clubs", "Hearts"]

def getcard():
    suitnum = random.randint(0, 3)
    cardnum = random.randint(0, 12)

    chosencard = cards[cardnum]
    suit = suits[suitnum]
    

    return chosencard, suit



    


  




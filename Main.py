import GetCardFunc


roundcount = 0
wincount = 0
earnings = 0
spent = 0
blackjacktrack = False
playertotal = 0
dealertotal = 0

pcard1 = 0
pcard2 = 0
dcard1 = card = 0


def reset_game():
   
    global blackjacktrack, playertotal, dealertotal
    global pcard1, pcard2, dcard1, dcard2
    global betamount

    blackjacktrack = False
    playertotal = 0
    dealertotal = 0
    pcard1 = 0
    pcard2 = 0
    dcard1 = 0
    dcard2 = 0
    betamount = 0




def newgame():

    global blackjacktrack 
    global spent
    global roundcount
    global betamount




    print("Welcome to BlackJack")
    betamount = 0
    betamount = int(input("New round. How much would you like to bet?: "))

    spent = spent + betamount
    roundcount = roundcount + 1


def dealcards():
    global playcard1 
    global playcard2 
    global dcard1  
    global dcard2
    global playertotal
    global dealertotal


    dcard1 = GetCardFunc.getcard()
    dcard2 = GetCardFunc.getcard()
    print("Dealer's Second Card is: ", dcard2)


    playcard1 = GetCardFunc.getcard()
    playcard2 = GetCardFunc.getcard()

    cardtoval()
    dealertotal = dcard1val + dcard2val
    playertotal = playcard1val + playcard2val

    print("You Have: ", playcard1, "and ", playcard2)

def payoutcalc():
    global earningsonhand, earnings
    global wincount
    global betamount
    

    if blackjacktrack == True:
        betamountmult = betamount * 1.5
        earningsonhand = betamount + betamountmult
        earnings = earnings + earningsonhand
        print ("You won $",earningsonhand, "on that hand")
        wincount = wincount + 1
    else:
        earningsonhand = betamount + betamount
        earnings = earnings + earningsonhand
        print ("You won $",earningsonhand, "on that hand")
        wincount = wincount + 1
    
 



def isblackjack():
    global playcard1 
    global playcard2 
    global dcard1  
    global dcard2 
    global playcard1val 
    global playcard2val 
    global dcard1val  
    global dcard2val 
    global aceholder
    global daceholder
    global blackjacktrack


#ace first card
    if playcard1[0] == 'Ace' :
        playcard1val = 11

        if playcard1val + playcard2val == 21:
            print("Black Jack!")
            blackjacktrack = True
            payoutcalc()

        elif playcard1val + playcard2val != 21:
            aceholder = int(input("Would you like the Ace as 1 or 11?: "))
            if aceholder == 11:
             playcard1val = 11
            elif aceholder == 1:
             playcard1val = 1

#ace second card
    if playcard2[0] == 'Ace' :
        playcard2val = 11

        if playcard1val + playcard2val == 21:
            print("Black Jack!")
            blackjacktrack = True
            payoutcalc()

        elif playcard1val + playcard2val != 21:
            aceholder = int(input("Would you like the Ace as 1 or 11?: "))
            if aceholder == 11:
             playcard2val = 11
            elif aceholder == 1:
             playcard2val = 1



      #Handling Blackjacks for dealer
    if dcard1[0] == 'Ace':
        dcard1val = 11
        if dcard1val + dcard2val == 21 and blackjacktrack == False:
            print("dealer has blackjack. you lose")
            
        

    #handling ace as 11 or 1 for dealer 
    if dcard1[0] == 'Ace' and dcard1val + dcard2val != 21:
        dcard1val = 11
        if dcard1val + dcard2val < 17:
            dcard1val = 1

        

    #handling ace as 11 or 1 for dealer's 2nd card
    if dcard2[0] == 'Ace' and dcard1val + dcard2val != 21:
        daceholder = int(input("Would you like the Ace as 1 or 11?: "))
        if daceholder == 11:
            dcard2val = 11
        elif daceholder == 1:
            dcard2val = 1

def cardsconvert(card_tuple):
    global newcardval


    cardchangetoNum = {
    "Ace" : 1,
    "2" : 2,
    "3" : 3,
    "4" : 4,
    "5" : 5,
    "6" : 6,
    "7" : 7,
    "8" : 8,
    "9" : 9,
    "10" : 10,
    "Jack" : 10,
    "Queen" : 10,
    "King" : 10
}
    
    newcardval = cardchangetoNum[card_tuple[0]]
    return newcardval


def cardtoval():

    global playcard1 
    global playcard2 
    global dcard1  
    global dcard2 
    global playcard1val 
    global playcard2val 
    global dcard1val  
    global dcard2val 
 


    cardstoNum = {
    "Ace" : 1,
    "2" : 2,
    "3" : 3,
    "4" : 4,
    "5" : 5,
    "6" : 6,
    "7" : 7,
    "8" : 8,
    "9" : 9,
    "10" : 10,
    "Jack" : 10,
    "Queen" : 10,
    "King" : 10
}
    
    

    playcard1val = cardstoNum[playcard1[0]]
    playcard2val = cardstoNum[playcard2[0]]
   


    dcard1val = cardstoNum[dcard1[0]]
    dcard2val = cardstoNum[dcard2[0]]
    

def dealerhit():
    global playcard1val
    global playcard2val
    global dcard1  
    global dcard2
    global playertotal
    global dealertotal

    print("Dealer First Card: ", dcard1)
    while dealertotal != 0 and dealertotal < 17:
        newdealcard = GetCardFunc.getcard()
        newdealvalue = cardsconvert(newdealcard)
        dealertotal = dealertotal + newdealvalue
        print("Dealer hit and got: ", newdealvalue)
        print("New Dealer Total: ", dealertotal)
        if dealertotal > 21:
            dealerbust()


def hitfornewcard():
    global playcard1val
    global playcard2val
    global dcard1  
    global dcard2
    global playertotal
    global dealertotal
    

    if playertotal > 21:
        playerbust()

    hitchoice = input("Hit or Stay (h or s): ")
    if hitchoice == "h":
        newcard = GetCardFunc.getcard()
        print(newcard)
        newvalue = cardsconvert(newcard)
        playertotal = playertotal + newvalue
        print("New Total: ", playertotal)
        hitfornewcard()

def playerbust():
    print("You Lose!")
    startnewgame()

def startnewgame():
    while True:
        startnew = input("Play again? (y or n): ")
        if startnew == "y":
            reset_game()
            main()  
            break
        elif startnew == "n":
            print("Total Amount Bet = ", spent)
            print("Total Earned = ", earnings - spent)
            print("Thanks for playing! Goodbye.")
            exit()
     

    
def dealerbust():
    blackjacktrack == False
    print("The Dealer busted")
    payoutcalc()

def push():
    print("You pushed with the dealer")
    startnewgame()

def main():

    newgame()
    dealcards()
    isblackjack()
    hitfornewcard()
    dealerhit()
    if playertotal == dealertotal:
        push()
    if playertotal > dealertotal and playertotal <= 21:
        payoutcalc()
        startnewgame()
    elif dealertotal > playertotal and dealertotal >= 17 and dealertotal <= 21:
        playerbust()
    

if __name__ == "__main__":
    main()
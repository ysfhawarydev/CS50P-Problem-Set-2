Amount = 50

while Amount > 0 :
    print("Amount Due:",Amount)
    Insert =  int(input("Insert Coin: "))

    if Insert == 25 or Insert == 10 or Insert == 5 :
        Amount -= Insert

print("Change Owed:",abs(Amount))         
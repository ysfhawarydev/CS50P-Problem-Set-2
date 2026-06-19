x = input("Input: ")
print("Output: ",end="")

for _ in x :
    
    if _.lower() not in ["a", "e", "i", "o", "u"] :
        print(_,end="")
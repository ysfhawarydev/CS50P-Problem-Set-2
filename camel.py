def main() :

    c = input("camelCase: ")
    snake(c)
    


def snake(c) :

    s = c
    print("snake_case: ",end="")

    for i in s :

        if i.isupper() :

            print("_" + i.lower(),end="")
        
        else :

            print(i,end="")


main()
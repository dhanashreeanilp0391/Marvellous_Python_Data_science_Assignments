
square = lambda No : No **2

def main():
    Data = [3,4,6,7,8,9]

    squarels = list(map(square,Data))

    print("List of Squares from list is : ",squarels)

if __name__ == "__main__":
    main()
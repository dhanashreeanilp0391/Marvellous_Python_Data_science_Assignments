Largest_num = lambda A,B,C : A if (A >= B and A >= C) else (B if B >= C else C)

def main():
    No1  = int(input("Enter the NO1 : "))
    No2 = int(input("Enter the No2 : "))
    No3 = int(input("Enter the No3 : "))

    print("Largest number from given numbers is : ",Largest_num(No1,No2,No3))

if __name__ == "__main__":
    main()

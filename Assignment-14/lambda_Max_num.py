Max_num = lambda A,B : A if A > B else B

def main():
    No1  = int(input("Enter the NO1 : "))
    No2 = int(input("Enter the No2 : "))

    print("Max number from given number is : ",Max_num(No1,No2))

if __name__ == "__main__":
    main()

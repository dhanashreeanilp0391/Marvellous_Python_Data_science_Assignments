def Add(A,B):
    sum = 0
    sum = A + B
    return sum

def main():
    No1  = int(input("No1 : "))
    No2 = int(input("No2 : "))

    Ans  = Add(No1,No2)
    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()
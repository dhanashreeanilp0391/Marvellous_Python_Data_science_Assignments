def Reverse_number(N):
    rev = 0
    while N > 0:
        last_digit = N % 10
        rev = (rev * 10) + last_digit
        N = N // 10
    return rev

def main():
    No = int(input("Enter the number  : "))
    Reverse = Reverse_number(No)
    print("Reverse number of given number is : ",Reverse)


if __name__ == "__main__":
    main()
def check_prime(Value):
    if Value <=1:
        return False
    for i in range(2,Value):
        if ((Value % i) == 0):
            return False
    return True


def main():
    No = int(input("Enter the number to check prime or not : "))
    if check_prime(No):
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ =="__main__":
    main()
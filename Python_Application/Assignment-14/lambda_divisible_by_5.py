check_divisible_by_5 = lambda N : N % 5 == 0

def main():
    No = int(input("Enter the number to check "))
    print(check_divisible_by_5(No))

if __name__ == "__main__":
    main()
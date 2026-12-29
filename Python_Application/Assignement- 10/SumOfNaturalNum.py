def main():
    No = int(input("Enter Number :"))
    Sum = 0
    for i in range(1, No+1):
        Sum += i
    print(f"Sum of first {No} natural numbers is {Sum}")

if __name__ == "__main__":
    main()
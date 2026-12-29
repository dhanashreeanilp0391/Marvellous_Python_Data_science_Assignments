
def main(): 
    n = int(input("Enter the number : "))
    binary = bin(n).replace("0b", "")
    print(f"The binary equivalent of {n} is {binary}")

if __name__ == "__main__":
    main()
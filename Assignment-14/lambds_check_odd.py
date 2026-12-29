Check_Odd = lambda No : (No % 2 != 0)

def main():
    No = int(input("Enter the number to check : "))
    print(Check_Odd(No))

    
if __name__ == "__main__":
    main()
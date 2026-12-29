
def main():
    No = int (input("Enter Number :"))
    
    if No % 3 == 0 and No % 5 == 0:
        print(f"{No} is divisible by both 3 and 5") 
    elif No % 3 == 0:
        print(f"{No} is divisible by 3")    
    elif No % 5 == 0:
        print(f"{No} is divisible by 5")
    else:
        print(f"{No} is not divisible by 3 or 5")

if __name__ == "__main__":
    main()
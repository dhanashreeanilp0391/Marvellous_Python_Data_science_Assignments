def main():
    No = int(input("Enter the number  : "))
    factor = 1
    print("Factors of given number are : ")
    while factor <= No:
        if No % factor == 0:
            print(factor)
        factor += 1 
    
if __name__ == "__main__":
    main()
def Summation(n):
    total = 0
    while n > 0:
        last_num = n % 10 
        total +=last_num 
        n = n//10
    return total

def main():
    No  = int(input("Enter the number for summation : "))
    total_of_digit = Summation(No)
    print("Total of digits is : ",total_of_digit)

if __name__ == "__main__":
    main()
def check_count(n):
    if n == 0:
        return 1
    cnt  = 0
    while n > 0:
        n = n//10
        cnt = cnt+1
    return cnt

def main():
    No = int(input("Enter the number for count the digits : "))
    Count = check_count(No)
    print("The count of digit of given number is : ",Count)


if __name__ == "__main__":
    main()
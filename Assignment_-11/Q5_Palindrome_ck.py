def isPalindrome(n):
    rev = 0
    org = n
    if n < 0:
        return False
    while n > 0:
        last_digit = n % 10
        rev = (rev * 10) + last_digit
        n = n // 10
    return (rev == org)


def main():
    No = int(input("Enter the number  : "))

    if (isPalindrome(No)):
        print("Palindrome")
    else:
        print("Not Palindrome")
   


if __name__ == "__main__":
    main()
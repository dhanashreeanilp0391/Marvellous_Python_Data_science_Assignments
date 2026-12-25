
def PerfectNumber(n):
    sum_of_divisors = 0
    for i in range(1, n):
        if n % i == 0:
            sum_of_divisors += i
    return sum_of_divisors == n

def main():
    n = int(input("Enter the number to check : "))
    if PerfectNumber(n):
        print(f"{n} is a perfect number.")
    else:
        print(f"{n} is not a perfect number.")      
    
if __name__ == "__main__":
    main()

def main():
        No = int (input("Enter Number :"))
        fact = 1
        for i in range(1,No+1):
            fact = fact * i 
        print(f"Factorial of {No} is {fact}")

if __name__ == "__main__":
     main()
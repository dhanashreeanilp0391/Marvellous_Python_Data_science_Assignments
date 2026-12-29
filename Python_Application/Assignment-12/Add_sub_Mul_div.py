Addition  = lambda a, b: a + b
Subtraction  = lambda a, b: a - b   
Multiplication  = lambda a, b: a * b
Division  = lambda a, b: a / b

def main():
    No1 = int(input("Enter the first number  : "))
    No2 = int(input("Enter the second number  : "))
    
    print("Addition of given numbers is : ", Addition(No1, No2))
    print("Subtraction of given numbers is : ", Subtraction(No1, No2))
    print("Multiplication of given numbers is : ", Multiplication(No1, No2))
    print("Division of given numbers is : ", Division(No1, No2))

if __name__ == "__main__":
    main()
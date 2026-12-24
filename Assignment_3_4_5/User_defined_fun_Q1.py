def multiplication(No1, No2):
    result = 0
    result = No1 * No2
    return result

def main():
    val1 = int(input("Enter first val1: "))
    val2 = int(input("Enter second val2: "))
    mul = multiplication(val1,val2)
    print("Multiplication of two numbers is : ",mul)

if __name__ == "__main__":
    main()

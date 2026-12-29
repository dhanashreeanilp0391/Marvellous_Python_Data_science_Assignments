from functools import reduce

Multiplication = lambda A,B : A * B

def main():
    Data = [1,3,4,2,6]
    Product= reduce(Multiplication,Data)
    
    print("Product of all list element is  : ",Product)

if __name__ == "__main__":
    main()
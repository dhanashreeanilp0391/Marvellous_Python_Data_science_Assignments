from functools import reduce


Add = lambda A , B : A + B

def main():
    Data = [3,4,2,6,7,8,9,10]

    Addition= reduce(Add,Data)
    
    print("DAta After Reduce : ",Addition)

if __name__ == "__main__":
    main()
from functools import reduce


Min_ele = lambda A,B : A if A < B else B

def main():
    Data = [1,3,4,2,6,7,8,9,10,23,12]

    Minimum_element= reduce(Min_ele,Data)
    
    print("Max Element form list is  : ",Minimum_element)

if __name__ == "__main__":
    main()
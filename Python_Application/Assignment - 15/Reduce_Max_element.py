from functools import reduce


Max_ele = lambda A,B : A if A > B else B

def main():
    Data = [1,3,4,2,6,7,8,9,10,23,12]

    Maximum_element= reduce(Max_ele,Data)
    
    print("Max Element form list is  : ",Maximum_element)

if __name__ == "__main__":
    main()
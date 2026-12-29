
check_divisible_by_3and5 = lambda N : (N % 5 == 0) and (N % 3 == 0)

def main():
    Data = list()  
    #Data = [15,3,5,30]

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements :")
    for i in range(Size):
        no  = int(input())
        Data.append(no)

    Final_list = list(filter(check_divisible_by_3and5,Data))

    print("Final List : ",Final_list)
    
if __name__ == "__main__":
    main()
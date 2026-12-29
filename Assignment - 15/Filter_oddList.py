Check_Odd = lambda No : No % 2 != 0

def main():
    Data = [3,4,2,6,7,8,9,10]
    
    Odd_list = list(filter(Check_Odd,Data))
    
    print("List of odd numbers from given list : ",Odd_list)

if __name__ == "__main__":
    main()
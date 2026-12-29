
Check_even = lambda No : No % 2 == 0

def main():
    Data = [3,4,2,6,7,8,9,10]

    Even_list = list(filter(Check_even,Data))
    
    print("List of even numbers from given list : ",Even_list)
    print("Count of even numbers : ", len(Even_list))

if __name__ == "__main__":
    main()
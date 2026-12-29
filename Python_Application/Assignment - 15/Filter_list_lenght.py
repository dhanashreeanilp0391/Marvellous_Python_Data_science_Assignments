
Check_lenght = lambda ls_str : len(ls_str) > 5

def main():
    Data = ["Dhanashree","Vedu","Sweety","Adhi","Vitu","Sanskar"]
    
    Lenght_ls = list(filter(Check_lenght,Data))
    
    print("String more than 5 lenghts are : ",Lenght_ls)

if __name__ == "__main__":
    main()
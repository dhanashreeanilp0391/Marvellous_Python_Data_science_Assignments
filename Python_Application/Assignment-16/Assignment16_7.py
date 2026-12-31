def Chk_Num(No):
    if No % 5 == 0:
        return True
    else:
        return False

def main():
    Number  = int(input("Enter Number :"))
    print(Chk_Num(Number))
    
if __name__ == "__main__":
    main()
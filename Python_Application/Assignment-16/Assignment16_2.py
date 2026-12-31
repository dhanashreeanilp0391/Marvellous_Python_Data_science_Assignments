
def Chk_Num(No):
    if No % 2 == 0:
        return True
    else:
        return False

def main():
    Number  = int(input("Enter Number :"))
    
    if (Chk_Num(Number)):
        print("Even Number")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()
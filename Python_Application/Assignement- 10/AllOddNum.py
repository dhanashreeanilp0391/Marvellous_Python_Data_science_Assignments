
def main():
    Number  = int(input("Enter Number :"))
    print(f"All odd numbers from 1 to {Number} are :")
    for i in range(1,Number+1,2):
        print(i)
if __name__ == "__main__":
    main()

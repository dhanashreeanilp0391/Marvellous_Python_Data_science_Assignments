
def main():
    Number  = int(input("Enter Number :"))
    print(f"All even numbers from 1 to {Number} are :")
    for i in range(2,Number+1,2):
        print(i)

if __name__ == "__main__":
    main()
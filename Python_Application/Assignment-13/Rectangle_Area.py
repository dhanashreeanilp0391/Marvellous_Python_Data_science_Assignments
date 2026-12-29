Area = lambda Width, Height : Width * Height

def main():
    Width = int(input("Enter the Width of rectangle : "))
    Height = int(input("Enter the Height of rectangle : "))
    print("The area of the rectangle is:", Area(Width, Height))

if __name__ == "__main__":
    main()
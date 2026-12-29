

def main():
    character = (input("Enter the character  : "))
    if character in "aeiouAEIOU":
        print("Given character is vowel")
    else:
        print("Given character is consonant")

if __name__ == "__main__":
    main()
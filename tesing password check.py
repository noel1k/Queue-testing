
     
def product_code():
    return input("Please input your code here: ")


def eight_characters(code):
    return len(code) == 8


def character_type(code):
    # First two characters must be A–Z
    return code[0].isalpha() and code[0].isupper() and \
           code[1].isalpha() and code[1].isupper()


def format_check(code):
    # Characters 2–7 must be digits
    for x in range(2, 8):
        if not code[x].isdigit():
            return False
    return True


def main():
    while True:  # repeat until valid
        code = product_code()

        if not eight_characters(code):
            print(" Code must be exactly 8 characters.\n")
            continue

        if not character_type(code):
            print("First two characters must be capital letters.\n")
            continue

        if not format_check(code):
            print("The last six characters must be digits.\n")
            continue

        print("Code format is valid!")
        break   # exit loop once it's valid


main()

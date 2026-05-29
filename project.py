
def main():
    while True:
        print("\n||THE CALCULATOR||")
        print("1.Addition\n2.Substraction\n3.Multiplication\n4.Division\n5.Exit")
        i = input("Mode of Choice:").strip()
        i = int(i)
        if i == 5:
            print("Quit")
            break
        if i in [1,2,3,4]:
            try:
                a = float(input("1st Number: "))
                b = float(input("2nd Number: "))
            except ValueError:
                print("Not a Valid Number")
                break
            if i == 1:
                print(f"Result: {ADD(a, b)}")
            elif i == 2:
                print(f"Result: {SUB(a, b)}")
            elif i == 3:
                print(f"Result: {MULT(a, b)}")
            elif i == 4:
                print(f"Result: {DIV(a, b)}")
        else:
            print("Not a Valid Choice")


def ADD(p,q) :
    return p + q
def SUB(p,q) :
    return p - q
def MULT(p,q) :
    return p * q
def DIV(p,q):
    if q == 0 :
        return "Error:Division By Zero Not Possible"
    else:
        return p/q
if __name__ == "__main__":
    main()

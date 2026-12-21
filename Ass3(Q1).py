#Write a function to accept two numbers and return their multiplication
def Multiplication(A,B):
    Result = 0
    Result = A*B
    return Result

def main():
    No1 = int(input("Enter first Number:"))
    No2 = int(input("Enter second Number:"))

    Ans = Multiplication(No1,No2)

    print("Multiplication is:",Ans)

if __name__ == "__main__":
    main()
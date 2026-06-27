#Program 2: Sum of Natural Numbers

def SumNatural(no):
    total = 0

    for i in range(1, no + 1):
        total += i

    print("Sum =", total)

num = int(input("Enter a number: "))
SumNatural(num)
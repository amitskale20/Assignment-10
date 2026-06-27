#Program 3: Factorial of a Number

def Factorial(no):
    fact = 1

    for i in range(1, no + 1):
        fact *= i

    print("Factorial =", fact)

num = int(input("Enter a number: "))
Factorial(num)
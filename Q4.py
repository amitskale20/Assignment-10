#Program 4: Even Numbers

def EvenNumbers(no):
    for i in range(2, no + 1, 2):
        print(i, end=" ")

num = int(input("Enter a number: "))
EvenNumbers(num)
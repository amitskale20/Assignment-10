#Program 5: Odd Numbers

def OddNumbers(no):
    for i in range(1, no + 1, 2):
        print(i, end=" ")

num = int(input("Enter a number: "))
OddNumbers(num)
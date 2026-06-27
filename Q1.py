#Program 1: Table of a Number

def Table(no):
    for i in range(1, 11):
        print(no * i)

num = int(input("Enter a number: "))
Table(num)
# Program to find the largest number among all three user inputs

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))
if a==b and b==c:
    print("All are equal!!")
elif a>=b and a>=c:
    print("a is the largest among all: ", a)
elif b>=a and b>=c:
    print("b is the largest among all: ", b)
else:
    print("c is the largest among all: ", c)

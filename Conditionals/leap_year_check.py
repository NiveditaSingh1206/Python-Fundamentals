# Program to check wheather a given year is a leap year

a = int(input("Enter the year you wanna check out: "))
if (a%400==0 or a%4==0) and (a%100!=0):
    print("Entered year is a leap year!!")
else:
    print("Entered year is not a leap year.")
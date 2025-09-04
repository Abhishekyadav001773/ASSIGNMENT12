# Write a python script to calculate sum of squares of first N natural numbers

n=int (input("Enter a number-:"))

print (f"Calculate sum of Square of first n natural number")

Total=0

for i in range (1,n+1):
    Total+=i**2

    print (f"The sum of {n} square natural number {Total}")
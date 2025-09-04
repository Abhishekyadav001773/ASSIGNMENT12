# Write a python script to calculate sum of cubes of first N natural numbers

n=int (input("Enter a number-:"))

print (f"Calculate sum of Cubes of first n natural number")

Total=0

for i in range (1,n+1):
    Total+=i**3

    print (f"The sum of {n} Cubes natural number {Total}")
# Write a python script to calculate sum of first N natural numbers

N=int (input("Enter a number-:"))

print (f"Calculate Sum of {N} Natural number")
Number=0
for i in range (1,N+1):
    Number+=i
    print (f"The sum of {N} natural {Number}")
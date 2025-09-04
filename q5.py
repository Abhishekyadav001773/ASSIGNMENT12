# Write a python script to calculate sum of first N even natural numbers
n=int (input("Enter a number-:"))
Total=0
for i in range (2,n+1,2):
    Total+=i
    print (Total)
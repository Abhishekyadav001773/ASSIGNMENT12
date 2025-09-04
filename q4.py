# Write a python script to calculate sum of first N odd natural numbers

n=int (input("Enter a number-:"))
Total=0
for i in range (1,n+1):
    Num=i*2

    Total+= (Num-1)
    print (Total)
# # Write a python script to print the octal equivalent of a given decimal number. (do not
# use oct() method)

n=int (input("Enter a number-:"))

if n==0:
    print ("The number is also (0)")
else:
    Octal=""
    while n>0:
        remainder=n%8
        Octal=str(remainder)+Octal
        n=n//8
print (f"The Number is {Octal}")

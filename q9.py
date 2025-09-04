# Write a python script to print binary equivalent of a given decimal number. (do not
# use bin() method)

n=int (input("Enter a number:"))

if n==0:
    print ("Binary Equivalent is.(0)")
else:
    binary=""
    while n>0:
        reminder=n%2
        binary=str(reminder)+binary
        n=n//2
print(f"The binary number is-:{binary}") 


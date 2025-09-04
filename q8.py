# Write a python script to count digits in a given number sum of the number
num=input("Enter a number-:")

digit_count=0

Sum_Digit=0

for ch in num:
    if '0'<=ch <='9':
        digit_count+=1
        Sum_Digit+=int(ch)
print(f"The Sum of digit is-:{Sum_Digit}")
print (f"The count of digit is -:{digit_count}")
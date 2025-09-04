# Write a python script to count digits in a given number 

num=input("Enter a number-:")

count=0


   
for digit in num:
     if digit.isdigit():
         
          count+=1
      
print (f"The number is {count}")

# Output the result

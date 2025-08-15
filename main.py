#Write a program to check if the number entered by the user is an Armstrong number or not?

number = int(input("Enter a number to check whether it is an Armstrong number or not: "))
digits = int(input("Enter the number of digits in the number: "))
original_number = number
sum = 0
while number > 0:
    n=number%10 
    n= n**digits
    sum = sum + n
    print(sum)
    number = number // 10
if sum==original_number:
    print("It is an Armstrong number.")
else:
    print("It is not an Armstrong number.")
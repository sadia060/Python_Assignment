# 20. Write a program to check whether a number is divisible by 5 or 11 or not.
num = int(input("Enter a number: "))

if num%5==0 and num%11==0:
    print(num, "is divisible by both 5 and 11")
elif num%5==0:
    print(num, "is divisible by 5")
elif num%11==0:
    print(num, "is divisible by 11")
else:
    print(num, "is neither divisible by 5 nor 11")
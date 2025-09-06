# 21. Write a program to check whether you are eligible to make a NID Card or not.
age = int(input("Enter your age: "))

if age<1:
    print("Not valid")
elif age<18:
    print("You are not eligible for NID Card")
else:
    print("You are eligible for NID Card")
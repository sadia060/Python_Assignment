# 17. Write a program to find the maximum between three numbers.
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# num3 = int(input("Enter third number: "))

# max_num = max(num1,num2,num3)
# print("Maximum number: ",max_num)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1>num2 and num1>num3:
    print("The maximum number is",num1)
elif num2>num1 and num2>num3:
    print("The maximum number is",num2)
else:
    print("The maximum number is",num3)
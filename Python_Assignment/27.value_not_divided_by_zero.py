# 27. Write a program to read four values a, b, c, and d from the terminal and evaluate the value of (a+b) to (c-d), and print the result, if c-d is not equal to zero.
a = int(input("Enter the first value (a): "))
b = int(input("Enter the second value (b): "))
c = int(input("Enter the third value (c): "))
d = int(input("Enter the fourth value (d): "))

val = (a+b)/(c-d)

if (c-d)!=0:
    print("Value: ",val)
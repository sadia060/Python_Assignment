# 10. Write a Program to enter P, T, and R and calculate simple interest.
P = float(input("Enter the value of principal: "))
T = int(input("Enter the value of time(year): "))
R = float(input("Enter the value of rate of interest(per year): "))

si = (P*T*R)/100
print("Simple interest value: ", si)
# 11. Write a program to enter P,T and R and calculate compound interest
P = float(input("Enter the value of principal: "))
T = int(input("Enter the value of time(year): "))
R = float(input("Enter the value of rate of interest(per year): "))

ci = P*((1+R/100)**T)-P
print("Compound interest value: ", ci)
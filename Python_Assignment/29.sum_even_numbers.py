# 29. Write a program to find the sum of all even numbers between 1 to n.
n = int(input("Enter a number: "))

total = 0

for i in range(1,n+1):
    if i%2==0:
        total += i
print("Total: ", total)
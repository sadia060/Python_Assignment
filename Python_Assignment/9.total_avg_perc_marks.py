# 9. Write a program to enter marks of five subjects and calculate the total, average and percentage
b = int(input("Enter marks for Bangla: "))
e = int(input("Enter marks for English: "))
m = int(input("Enter marks for Math: "))
p = int(input("Enter marks for Physics: "))
c = int(input("Enter marks for Chemistry: "))

total = b+e+m+p+c
avg = total/5
perc = (total/500)*100

print("Total Marks: ", total)
print("Average: ", avg)
print("Percentage: ",perc,"%")
# 25. Write a program to find the eligibility for admission to a professional course base on the following criteria:
#     Marks in MATHS >= 65
#     Marks in PHY >= 55
#     Marks in CHEM >= 50
#     Or,
#     Total in all three subjects => 180
#     Or,
#     Total in Math and physics >=140.

m = int(input("Enter marks for Math: "))
p = int(input("Enter marks for Physics: "))
c = int(input("Enter marks for Chemistry: "))

tot = m+p+c

if (m>=65 and p>=55 and c>=50) or tot>=180 or m+p>=140:
    print("Eligible for the course")
else:
    print("Not eligible for the course")
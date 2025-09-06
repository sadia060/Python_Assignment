# 6. Write a program to find the third angle of a triangle if two angles are given
ang1 = int(input("Enter the value of first angle: "))
ang2 = int(input("Enter the value of second angle: "))

ang3 = 180 - (ang1 + ang2)
print("Third Angle is: ", ang3)
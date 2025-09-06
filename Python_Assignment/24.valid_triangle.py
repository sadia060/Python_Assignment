# 24. Write a program to input the angles of a triangle and check whether a triangle is valid or not.
ang1 = float(input("Enter first angle: "))
ang2 = float(input("Enter second angle: "))
ang3 = float(input("Enter third angle: "))

if ang1>0 and ang2>0 and ang3>0:
    tot = ang1+ang2+ang3
    if tot==180:
        print("The triangle is valid")
    else:
        print("The triangle is not valid")
else:
    print("The triangle is not valid")
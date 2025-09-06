# 28. Write a program that takes the integer number of a student and finds out the grade using a switch case statement following the grading system.
#     A = 90-100
#     B+ = 87-89
#     B = 84-86
#     B- = 80-83
#     C+ = 77-79
#     C = 74-76
#     C- = 70-73
#     D+ = 65-69
#     D = 60-64  
#     F = Below 60

num = int(input("Enter a number: "))

match num:
    case x if 90<=x<=100:
        print("Grade A")
    case x if 87<=x<=89:
        print("Grade B+")
    case x if 84<=x<=86:
        print("Grade B")
    case x if 80<=x<=83:
        print("Grade B-")
    case x if 77<=x<=79:
        print("Grade C+")
    case x if 74<=x<=76:
        print("Grade C")
    case x if 70<=x<=73:
        print("Grade C-")
    case x if 65<=x<=69:
        print("Grade D+")
    case x if 60<=x<=64:
        print("Grade D")
    case x if x<60:
        print("Grade F")
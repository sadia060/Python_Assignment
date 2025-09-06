# 5. Write a program to calculate the perimeter and area of a circle with a given radius
import math
r = float(input("Enter the value of the radius: "))

perimeter = 2*math.pi*r
area = math.pi*r*r

print("Perimeter of the Circle: ", perimeter)
print("Area of the Circle: ", area)
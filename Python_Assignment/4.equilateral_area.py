# 4. Write a program to calculate the area of an equilateral triangle
import math
side = float(input("Enter the value of the side: "))

area = (math.sqrt(3) * side * side) / 4
print("Area of the equilateral triangle: ", area)
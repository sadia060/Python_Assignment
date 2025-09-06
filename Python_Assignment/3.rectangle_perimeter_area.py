# 3. Write a program to enter the length and breadth of a rectangle and find its perimeter and area
length = float(input("Enter the length of the rectangle: "))
breadth = float(input("Enter the breadth of the rectangle: "))

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area of the rectangle: ", area)
print("Perimeter of the rectangle: ", perimeter)
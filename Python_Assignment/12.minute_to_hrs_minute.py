# 12. Write a program that takes minutes as input and displays the total number of hours and minutes.
minute = int(input("Enter the value of minute: "))

hours_value = minute//60
minute_value = minute%60

print(hours_value,"hours", minute_value, "minutes")
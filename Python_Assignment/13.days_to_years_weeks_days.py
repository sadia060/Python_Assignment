# 13. Write a program to convert specified days into years, weeks and the rest of the days.
day = int(input("Enter days: "))

years = day//365
weeks = (day%365)//7
days = (day%365)%7

print(years,"years", weeks, "weeks", days, "days")
# 26. Write a program to read the temperature in centigrade and display a suitable message according to the temperature state below:
#     Temp < 0 then Freezing weather
#     Temp 0-10 then very cold weather
#     Temp 10-20 then cold weather
#     Temp 20-30 then Normal in Temp
#     Temp 30-40 then it’s hot
#     Temp >=40 then it’s very hot.

temp = int(input("Enter the temperature value(in Centigrade): "))

if temp<0:
    print("Freezing weather")
elif temp>=0 and temp<10:
    print("Very cold weather")
elif temp>=10 and temp<20:
    print("Cold weather")
elif temp>=20 and temp<30:
    print("Normal in Temp")
elif temp>=30 and temp<40:
    print("It's hot")
else:
    print("It's very hot")
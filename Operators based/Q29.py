# Take a number of seconds and convert it into hours, minutes and seconds.

sec=int(input("Enter number of seconds: "))

# hours=(sec//60)//60
# min=(sec//60)%60
# seconds=(sec%60)%60
# print(hours)
# print(min)
# print(seconds)
print(f"Hour:{(sec//60)//60},Min={(sec//60)%60},sec={(sec%60)%60}")


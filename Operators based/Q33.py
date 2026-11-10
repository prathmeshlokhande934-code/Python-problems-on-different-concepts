# Take total distance in kilometers and convert it into meters and centimeters.
total_distance=float(input("Enter distance in Km:"))

if total_distance>0:
    # 1km=1000m=1000*100
    print(f"Distance in metters={total_distance*1000}\nDistance in cm={total_distance*100000}")
else:
    print("Invalid input !...Please enter valid distance")
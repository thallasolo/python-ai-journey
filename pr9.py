import winsound
import time

hours  = int(input("Enter hours:"))
minutes = int(input("Enter the minutes:"))
seconds = int(input("Enter the seconds:"))
start = hours * 3600 + minutes * 60 + seconds
for i in range(start,0,-1):
    Hours = i // 3600
    Minutes = i % 3600 // 60
    seconds = i % 60
    print(f"{Hours:02d}:{Minutes:02d}:{seconds:02d}",end="\r")
    if i == 10:

     print("Time is Running out")
    time.sleep(1)
print("Times up!!!'😭😭")
winsound.Beep(1000,500)
    
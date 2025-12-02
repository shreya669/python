# Print a count down before something "exciting" happens like launching or "happy new year".

import time

count=int(input("Enter the Count Number : "))

print("\n CounDown Starts Now : ")

for i in range (count , 0 ,-1):
    print(i)
    time.sleep(1)

print(" \n Happy New Year")


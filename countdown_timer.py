import time

second = int(input("Enter time in second : "))

while second > 0:
    print("Time left:",second,"Second")
    time.sleep(1)
    second -= 1
    
print("Times up!")
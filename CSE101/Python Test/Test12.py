from datetime import *
i = 0
while i == 0:
    now = datetime.now()
    print("Current time:", now.strftime("%H:%M:%S"))
    if now.strftime("%H:%M:%S") == "06:33:12":
        i = 1
        print("Time End")

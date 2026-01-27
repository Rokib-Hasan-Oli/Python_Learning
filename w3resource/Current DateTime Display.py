import datetime
Time= datetime.datetime.now()
print("Current date and time : ")
print(Time.strftime("%Y-%m-%d %H:%M:%S"))
print("Current year:", Time.strftime("%Y"))
test1= datetime.timezone.utc.min
print("UTC time zone:", test1)

import time

minutes=input("Minutes or Seconds? (m/s):")
if minutes == "m":
    minutes=int(input("Enter the number of minutes:"))
    seconds=minutes*60
    print("seconds")
    time.sleep(1)
    seconds=seconds-1
elif minutes =="s":
    seconds=int(input("Enter the number of seconds:"))
    print("seconds")
    time.sleep(1)
    seconds=seconds-1

try:
    while seconds > 0:
        print(f"Time left: {seconds} seconds")
        time.sleep(1)
        seconds=seconds-1
    print("Done!")
except KeyboardInterrupt:
    print("Timer stopped.")

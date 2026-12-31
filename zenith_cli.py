import time:

minutes=int(input("How many minutes?")
seconds= minutes*60
while seconds>60:
  print(seconds)
  time.sleep(1)
  seconds=seconds-1

print("Done!")

import time
import subprocess

minutes=int(input("How many minutes?"))
seconds= minutes*60
try:
  while seconds>60:
    print(seconds)
    time.sleep(1)
    seconds=seconds-1
    print("\nDone!")
except KeyboardInterrupt:
   print("\nAlright")

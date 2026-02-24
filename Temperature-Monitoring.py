max=float(input("Max:"))
min=float(input("Min:"))
import random
import time 

while(1):
    temperature=random.random()
    temperature*=100


    if temperature <min:
        print("Alert your device is too cold")
    elif temperature >max:
        print("Alert your device is too hot")
    else:
        print("All right")
    print(temperature)
    time.sleep(2)

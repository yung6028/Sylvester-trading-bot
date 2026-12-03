MODE = "DEMO"
import time
import random
print("Sylvester Bot Started")
print("Mode: DEMO")
balance = 1000.0
while True:
    price = random.uniform(100, 110)
    print(f"Price: {price:.2f} Balance: ${balance:.2f}")
    if price < 104:
        print("BUY signal")
        balance += 5
    else:
        print("WAIT")
    time.sleep(5)

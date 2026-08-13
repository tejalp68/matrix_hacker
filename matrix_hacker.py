import random
import time
import sys

try:
    while True:
        line = "         ".join(random.choice(['0','1']) for _ in range(20))  ## 
        print(line)
        time.sleep(0.1)  # controls speed of printing
except KeyboardInterrupt:
    print("\nStopped.")

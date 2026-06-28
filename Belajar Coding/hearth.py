import math
import time
import os
import sys

# fungsi clear layar
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

for frame in range(100):
    clear()
    
    scale = 1 + 0.2 * math.sin(frame * 0.3)  # efek detak
    
    for y in range(30, -30, -1):
        for x in range(-60, 60):
            x_scaled = x / (30.0 * scale)
            y_scaled = y / (15.0 * scale)
            
            formula = (x_scaled**2 + y_scaled**2 - 1)**3 - x_scaled**2 * y_scaled**3
            
            if formula <= 0:
                sys.stdout.write("*")   # aman untuk semua versi
            else:
                sys.stdout.write(" ")
        sys.stdout.write("\n")
    
    sys.stdout.flush()  # penting untuk update tampilan
    time.sleep(0.05)
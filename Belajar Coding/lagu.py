import time
import sys

# Fungsi animasi mengetik
def ketik(teks, delay=0.05):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Lirik lagu
lirik = [
    ("I'm looking back on things i've done", 0.12),
    ("I never wanna play the same old part", 0.14),
    ("i'll keep you in the dark", 0.13),
    ("Now let me show you the shape of my heart", 0.10),
    ("..........", 0.17),
    ("I was trying to be someone", 0.19),
    ("I played my part", 0.10),
    ("kept you in the dark", 0.09),
    ("Now let me show you the shape of my heart...", 0.09),
]

# Menampilkan lirik 
for teks, kecepatan in lirik:
    ketik(teks, kecepatan)
    time.sleep(0.8)
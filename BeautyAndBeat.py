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
    ("I'm coming for ya, I'm coming for ya", 0.06),
    ("Cause all I need is a beauty and a beat", 0.05),
    ("Who can make my life complete", 0.05),
    ("It's all 'bout you, when the music makes you move", 0.05),
    ("Baby do it like you do", 0.06),
]

# Menampilkan lirik
for teks, kecepatan in lirik:
    ketik(teks, kecepatan)
    time.sleep(0.8)
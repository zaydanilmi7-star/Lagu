maks_percobaan = 3
percobaan = 0


while True:
    
    
    warna = input("Masukkan warna (merah, kuning, hijau): ")
    
    if warna == "merah":
        print("BERHENTI!")
    elif warna == "kuning":
        print("HATI-HATI")
    elif warna == "hijau":
        print("JALAN")
        

    else:
        
        percobaan += 1
        sisa_percobaan = maks_percobaan - percobaan
        print(f"WARNA TIDAK VALID")
        print(f"SILAHKAN COBA LAGI")
        if sisa_percobaan > 0:
            print("sisa percobaan:", sisa_percobaan)
        else:
            print("Kesempatan percobaan telah habis")
            print("Program keluar")
            exit()
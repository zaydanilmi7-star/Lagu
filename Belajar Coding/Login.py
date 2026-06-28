# Login System =======================================
from datetime import datetime
maks_percobaan = 3
percobaan = 0

while True:

    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    if username == "Jidan" and password == "Jidan1234":
        print("\nLogin berhasil")
        print("Selamat datang, Jidan!")
        input("\nTekan Enter untuk melanjutkan...")

        break

    else:

        percobaan += 1
        sisa = maks_percobaan - percobaan
        print("\nUsername atau password salah")

        if sisa > 0:
            print(f"Sisa percobaan: {sisa}")

        else:
            print("Kesempatan login habis")
            print("Program ditutup")

            exit()


import random

notes = []
todo_list = []

hp = 100
gold = 0
level = 1
exp = 0

pet_lapar = 100
pet_bahagia = 100
pet_energi = 100

uang_toko = 1000
level_toko = 1


# Halaman Utama =======================================
print ("=" * 40)
print ("           Project Python Jidan")
print("=" * 40)

while True:

    print("=" * 17, "MENU", "=" * 17)
    print("1. Kalkulator")
    print("2. Notes")
    print("3. To Do List")
    print("4. Kalkulator Umur")
    print("5. Konverter Lengkap")
    print("6. Game")
    print("7. Keluar")

    pilih = input("Pilih menu: ")


# Kalkulator =======================================

    if pilih == "1":

        while True:

            print("\n===== KALKULATOR =====")
            print("1. Tambah")
            print("2. Kurang")
            print("3. Kali")
            print("4. Bagi")
            print("5. Kembali")

            pilih_kalkulator = input("Pilih menu: ")

            if pilih_kalkulator == "5":
                break

            a = float(input("Masukkan angka pertama: "))
            b = float(input("Masukkan angka kedua: "))

            if pilih_kalkulator == "1":
                print("Hasil:", a + b)

            elif pilih_kalkulator == "2":
                print("Hasil:", a - b)

            elif pilih_kalkulator == "3":
                print("Hasil:", a * b)

            elif pilih_kalkulator == "4":

                if b != 0:
                    print("Hasil:", a / b)

                else:
                    print("Tidak bisa dibagi 0")

            else:
                print("Menu tidak tersedia")
                print("Silahkan pilih lagi")


# Catatan / Notes =======================================

    elif pilih == "2":

        while True:

            print("\n===== NOTES =====")
            print("1. Tambah Notes")
            print("2. Lihat Notes")
            print("3. Hapus Semua Notes")
            print("4. Kembali")

            pilih_notes = input("Pilih menu: ")

            if pilih_notes == "1":
                note = input("Masukkan notes: ")
                notes.append(note)
                print("Notes berhasil ditambahkan")

            elif pilih_notes == "2":
                print("\n===== DAFTAR NOTES =====")

                if len(notes) == 0:
                    print("Belum ada notes")

                else:
                    nomor = 1
                    for note in notes:
                        print(f"{nomor}. {note}")
                        nomor += 1
                        
            elif pilih_notes == "3":
                notes.clear()
                print("Semua notes berhasil dihapus")

            elif pilih_notes == "4":

                break

            else:
                print("Menu tidak tersedia")
                print("Silahkan pilih lagi")

# To Do List =======================================

    elif pilih == "3":

        while True:

            print("\n===== TO DO LIST =====")
            print("1. Tambah Tugas")
            print("2. Lihat Tugas")
            print("3. Hapus Semua Tugas")
            print("4. Kembali")

            pilih_todo = input("Pilih menu: ")

            if pilih_todo == "1":
                tugas = input("Masukkan tugas: ")
                todo_list.append(tugas)
                print("Tugas berhasil ditambahkan")

            elif pilih_todo == "2":
                print("\n===== DAFTAR TUGAS =====")

                if len(todo_list) == 0:
                    print("Belum ada tugas")

                else:
                    nomor = 1
                    for tugas in todo_list:
                        print(f"{nomor}. {tugas}")
                        nomor += 1

            elif pilih_todo == "3":
                todo_list.clear()
                print("Semua tugas berhasil dihapus")

            elif pilih_todo == "4":

                break

            else:
                print("Menu tidak tersedia")
                print("Silahkan pilih lagi")


# Kalkulator Umur =======================================

    elif pilih == "4":

        tanggal = int(input("Tanggal: "))
        bulan = int(input("Bulan: "))
        tahun = int(input("Tahun: "))
        sekarang = datetime.now()
        
        umur = sekarang.year - tahun
        
        if (sekarang.month, sekarang.day) < (bulan, tanggal):
            umur -= 1

        print(f"Umur kamu sekarang: {umur} tahun")


# Konverter Nilai Lengkap =======================================

    elif pilih == "5":

        while True:

            print("\n===== KONVERTER =====")
            print("1. Suhu")
            print("2. Panjang / Jarak")
            print("3. Berat")
            print("4. Volume")
            print("5. Waktu")
            print("6. Kecepatan")
            print("7. Luas")
            print("8. Kembali")

            pilih_konverter = input("Pilih menu: ")


            # Suhu =========================================
            
            if pilih_konverter == "1":

                print("\n=== KONVERTER SUHU ===")
                print("1. Celcius ke Fahrenheit")
                print("2. Fahrenheit ke Celcius")

                suhu = input("Pilih menu: ")

                if suhu == "1":
                    c = float(input("Masukkan Celcius: "))
                    f = (c * 9/5) + 32
                    print("Hasil:", f, "F")

                elif suhu == "2":
                    f = float(input("Masukkan Fahrenheit: "))
                    c = (f - 32) * 5/9
                    print("Hasil:", c, "C")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")


            # Jarak / Panjang =========================================
            
            elif pilih_konverter == "2":

                print("\n=== KONVERTER PANJANG ===")
                print("1. Meter ke Kilometer")
                print("2. Kilometer ke Meter")
                print("3. Centimeter ke Meter")
                print("4. Meter ke Centimeter")

                panjang = input("Pilih menu: ")

                if panjang == "1":
                    meter = float(input("Masukkan meter: "))
                    hasil = meter / 1000
                    print("Hasil:", hasil, "km")

                elif panjang == "2":
                    km = float(input("Masukkan kilometer: "))
                    hasil = km * 1000
                    print("Hasil:", hasil, "meter")

                elif panjang == "3":
                    cm = float(input("Masukkan centimeter: "))
                    hasil = cm / 100
                    print("Hasil:", hasil, "meter")

                elif panjang == "4":
                    meter = float(input("Masukkan meter: "))
                    hasil = meter * 100
                    print("Hasil:", hasil, "cm")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")


            # Berat =========================================
            
            elif pilih_konverter == "3":

                print("\n=== KONVERTER BERAT ===")
                print("1. Kilogram ke Gram")
                print("2. Gram ke Kilogram")

                berat = input("Pilih menu: ")

                if berat == "1":
                    kg = float(input("Masukkan kilogram: "))
                    hasil = kg * 1000
                    print("Hasil:", hasil, "gram")

                elif berat == "2":
                    gram = float(input("Masukkan gram: "))
                    hasil = gram / 1000
                    print("Hasil:", hasil, "kg")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")


            #Volume =========================================
            
            elif pilih_konverter == "4":

                print("\n=== KONVERTER VOLUME ===")
                print("1. Liter ke Mililiter")
                print("2. Mililiter ke Liter")
                print("3. CM kubik ke M kubik")
                print("4. M kubik ke CM kubik")

                volume = input("Pilih menu: ")

                if volume == "1":
                    liter = float(input("Masukkan liter: "))
                    hasil = liter * 1000
                    print("Hasil:", hasil, "ml")

                elif volume == "2":
                    ml = float(input("Masukkan mililiter: "))
                    hasil = ml / 1000
                    print("Hasil:", hasil, "liter")
                    
                elif volume == "3":
                    cm3 = float(input("Masukkan cm kubik: "))
                    hasil = cm3 / 1000000
                    print("Hasil:", hasil, "m kubik")
                    
                elif volume == "4":
                    m3 = float(input("Masukkan m kubik: "))
                    hasil = m3 * 1000000
                    print("Hasil:", hasil, "cm kubik")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")


            # Waktu =========================================
            
            elif pilih_konverter == "5":

                print("\n=== KONVERTER WAKTU ===")
                print("1. Jam ke Menit")
                print("2. Menit ke Detik")
                print("3. Detik ke Menit")
                print("4. Menit ke Jam")

                waktu = input("Pilih menu: ")

                if waktu == "1":
                    jam = float(input("Masukkan jam: "))
                    hasil = jam * 60
                    print("Hasil:", hasil, "menit")

                elif waktu == "2":
                    menit = float(input("Masukkan menit: "))
                    hasil = menit * 60
                    print("Hasil:", hasil, "detik")

                elif waktu == "3":
                    detik = float(input("Masukkan detik: "))
                    hasil = detik / 60
                    print("Hasil:", hasil, "menit")

                elif waktu == "4":
                    menit = float(input("Masukkan menit: "))
                    hasil = menit / 60
                    print("Hasil:", hasil, "jam")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")
                    

            # Kecepatan =========================================
            
            elif pilih_konverter == "6":

                print("\n=== KONVERTER KECEPATAN ===")
                print("1. Km/jam ke m/s")
                print("2. m/s ke Km/jam")

                kecepatan = input("Pilih menu: ")

                if kecepatan == "1":
                    kmh = float(input("Masukkan km/jam: "))
                    hasil = kmh / 3.6
                    print("Hasil:", hasil, "m/s")

                elif kecepatan == "2":
                    ms = float(input("Masukkan m/s: "))
                    hasil = ms * 3.6
                    print("Hasil:", hasil, "km/jam")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")
                    
                    
                    
            # Luas =========================================
            
            elif pilih_konverter == "7":
                
                print("\n=== KONVERTER LUAS ===")
                print("1. CM Persegi ke M Persegi")
                print("2. CM Persegi ke KM Persegi")
                print("3. M Persegi ke CM Persegi")
                print("4. M Persegi ke KM Persegi")
                print("5. KM Persegi ke CM Persegi")
                print("6. KM Persegi ke M Persegi")
                
                luas = input("Pilih menu: ")
                
                if luas == "1":
                    cm2 = float(input("Masukkan cm persegi: "))
                    hasil = cm2 / 10000
                    print("Hasil:", hasil, "m persegi")
                    
                elif luas == "2":
                    cm2 = float(input("Masukkan cm persegi: "))
                    hasil = cm2 / 10000000000
                    print("Hasil:", hasil, "km persegi")
                    
                elif luas == "3":
                    m2 = float(input("Masukkan m persegi: "))
                    hasil = m2 * 10000
                    print("Hasil:", hasil, "cm persegi")
                    
                elif luas == "4":
                    m2 = float(input("Masukkan m persegi: "))
                    hasil = m2 / 1000000
                    print("Hasil:", hasil, "km persegi")
                    
                elif luas == "5":
                    km2 = float(input("Masukkan km persegi: "))
                    hasil = km2 * 10000000000
                    print("Hasil:", hasil, "cm persegi")
                    
                elif luas == "6":
                    km2 = float(input("Masukkan km persegi: "))
                    hasil = km2 * 1000000
                    print("Hasil:", hasil, "m persegi")
                    
                else:
                    print("Menu tidak tersedia")
                    print("Silahkan pilih lagi")
                    

            # Kembali =========================================
            
            elif pilih_konverter == "8":

                break


            
            # Menu tidak tersedia =========================================
            else:

                print("Menu tidak tersedia")
                print("Silahkan pilih lagi")


    # Game =========================================
    
    elif pilih == "6":

        while True:

            print("\n=== GAME CENTER ===")
            print("1. Tebak Angka")
            print("2. Batu Gunting Kertas")
            print("3. RPG")
            print("4. Pet Simulator")
            print("5. Tycoon Toko")
            print("6. Kembali")

            game = input("Pilih game: ")
            
            
            # Tebak Angka =========================================
            
            if game == "1":

                angka_rahasia = random.randint(1,100)

                while True:
                    tebakan = int(input("Tebak angka (1-100): "))

                    if tebakan < angka_rahasia:
                        print("Terlalu kecil")

                    elif tebakan > angka_rahasia:
                        print("Terlalu besar")

                    else:
                        print("Benar!")
                        
                        break
                    
                    
            # Batu Gunting Kertas =========================================
                    
            elif game == "2":

                pilihan = ["batu", "gunting", "kertas"]
                komputer = random.choice(pilihan)
                pemain = input("Pilih batu, gunting, atau kertas: ")
                print("Komputer memilih:", komputer)
                
                if pemain == komputer:
                    print("Seri!")
                    
                elif (
                    pemain == "batu" and komputer == "gunting"
                    or
                    pemain == "gunting" and komputer == "kertas"
                    or
                    pemain == "kertas" and komputer == "batu"
                ):
                    print("Kamu menang!")
                    
                else:
                    print("Kamu kalah!")
                    
                    
            # RPG =========================================
                    
            elif game == "3":
                
                monster_hp = random.randint(20,50)
                print("Monster muncul!")
                
                while monster_hp > 0:
                    print("HP Monster:", monster_hp)
                    input("Tekan Enter untuk menyerang")
                    serang = random.randint(5,15)
                    monster_hp -= serang
                    print("Kamu menyerang", serang, "damage")

                print("Monster kalah!")
                gold += 10
                exp += 10

                print("Gold +10")
                print("EXP +10")
            
            
            # Pet Simulator =========================================
        
            elif game == "4":
            
                while True:
                    
                    print("\n=== PET ===")
                    print("Lapar: ", pet_lapar)
                    print("Bahagia: ", pet_bahagia)
                    print("Energi: ", pet_energi)
                    
                    print("1. Beri Makan")
                    print("2. Bermain")
                    print("3. Tidur")
                    print("4. Kembali")
                    
                    pet = input("Pilih aksi: ")
                    
                    if pet == "1":
                        pet_lapar += 10
                        
                    elif pet == "2":
                        pet_bahagia += 10
                        
                    elif pet == "3":
                        pet_energi += 10
                        
                    elif pet == "4":
                        break
                    
                    
            # Tycoon Toko =========================================
                    
            elif game == "5":

                while True:
                    
                    print("\n=== TYCOON TOKO ===")
                    print("Uang: ", uang_toko)
                    print("Level Toko: ", level_toko)
                    
                    print("1. Jual Barang")
                    print("2. Upgrade Toko")
                    print("3. Kembali")
                    
                    toko = input("Pilih: ")
                    
                    if toko == "1":
                        pelanggan = random.randint(1,5)
                        pemasukan = pelanggan * 100
                        uang_toko += pemasukan
                        
                        print("Pelanggan hari ini:", pelanggan) 
                        print("Pemasukan:", pemasukan)
                        print("Uang sekarang:", uang_toko)
                    
                    elif toko == "2":
                        biaya = level_toko * 500
                        if uang_toko >= biaya:
                            uang_toko -= biaya
                            level_toko += 1
                            print("Toko berhasil diupgrade!")
                            print("Level Toko:", level_toko)
                            print("Uang tersisa:", uang_toko)
                            
                        else:
                            print("Uang tidak cukup untuk upgrade")
                            
                    elif toko == "3":
                        break
                    
                    
            # Kembali =========================================
                    
            elif game == "6":

                break
            
            
    # Keluar =========================================
            
    elif pilih == "7":

        print("Terima kasih telah menggunakan program ini!")
        break
            
            

    # Menu tidak tersedia =========================================
    
    else:

        print("Menu tidak tersedia")
        print("Silahkan pilih lagi")
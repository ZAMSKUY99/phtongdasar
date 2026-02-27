import math

def persegi():
    sisi = float(input("Masukkan panjang sisi: "))
    luas = sisi * sisi
    keliling = 4 * sisi
    print("Luas Persegi =", luas)
    print("Keliling Persegi =", keliling)

def persegi_panjang():
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    print("Luas Persegi Panjang =", luas)
    print("Keliling Persegi Panjang =", keliling)

def trapesium():
    sisi_a = float(input("Masukkan sisi atas: "))
    sisi_b = float(input("Masukkan sisi bawah: "))
    sisi_miring1 = float(input("Masukkan sisi miring 1: "))
    sisi_miring2 = float(input("Masukkan sisi miring 2: "))
    tinggi = float(input("Masukkan tinggi: "))
    
    luas = 0.5 * (sisi_a + sisi_b) * tinggi
    keliling = sisi_a + sisi_b + sisi_miring1 + sisi_miring2
    
    print("Luas Trapesium =", luas)
    print("Keliling Trapesium =", keliling)

while True:
    print("\n=== MENU BANGUN DATAR ===")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Trapesium")
    print("4. Keluar")
    
    pilihan = input("Pilih menu (1-4): ")
    
    if pilihan == "1":
        persegi()
    elif pilihan == "2":
        persegi_panjang()
    elif pilihan == "3":
        trapesium()
    elif pilihan == "4":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid, coba lagi.")
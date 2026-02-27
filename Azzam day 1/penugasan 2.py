import math

def volume_tabung():
    jari_jari = float(input("Masukkan jari-jari tabung: "))
    tinggi = float(input("Masukkan tinggi tabung: "))
    
    volume = math.pi * jari_jari**2 * tinggi
    print("Volume Tabung =", volume)

def volume_balok():
    panjang = float(input("Masukkan panjang balok: "))
    lebar = float(input("Masukkan lebar balok: "))
    tinggi = float(input("Masukkan tinggi balok: "))
    
    volume = panjang * lebar * tinggi
    print("Volume Balok =", volume)

while True:
    print("\n=== MENU BANGUN RUANG ===")
    print("1. Volume Tabung")
    print("2. Volume Balok")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1-3): ")
    
    if pilihan == "1":
        volume_tabung()
    elif pilihan == "2":
        volume_balok()
    elif pilihan == "3":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid, coba lagi.")
def hitung_rata_rata(daftar_nilai):
    total = sum(daftar_nilai)
    jumlah = len(daftar_nilai)
    rata_rata = total / jumlah
    return rata_rata

# Input jumlah nilai
jumlah_data = int(input("Masukkan jumlah nilai: "))

nilai_list = []

# Input nilai satu per satu
for i in range(jumlah_data):
    nilai = float(input(f"Masukkan nilai ke-{i+1}: "))
    nilai_list.append(nilai)

# Memanggil function
hasil = hitung_rata_rata(nilai_list)

print("Rata-rata nilai adalah =", hasil)
class Siswa:
    def __init__(self, nis, nama, kelas, nilai):
        self.nis = nis
        self.nama = nama
        self.kelas = kelas
        self.nilai = nilai

    def tampilkan_data(self):
        print("\n=== DATA SISWA ===")
        print("NIS   :", self.nis)
        print("Nama  :", self.nama)
        print("Kelas :", self.kelas)
        print("Nilai :", self.nilai)

    def status_kelulusan(self):
        if self.nilai >= 75:
            print("Status: LULUS")
        else:
            print("Status: TIDAK LULUS")


# Input data siswa
nis = input("Masukkan NIS   : ")
nama = input("Masukkan Nama  : ")
kelas = input("Masukkan Kelas : ")
nilai = float(input("Masukkan Nilai : "))

# Membuat object
siswa1 = Siswa(nis, nama, kelas, nilai)

# Menampilkan data
siswa1.tampilkan_data()
siswa1.status_kelulusan()
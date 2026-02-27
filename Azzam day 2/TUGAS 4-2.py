# Class Induk
class BangunDatar:
    def hitung_luas(self):
        pass   # Method akan dioverride di class anak


# Class Persegi
class Persegi(BangunDatar):
    def __init__(self, sisi):
        self.sisi = sisi

    def hitung_luas(self):
        return self.sisi * self.sisi


# Class Persegi Panjang
class PersegiPanjang(BangunDatar):
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def hitung_luas(self):
        return self.panjang * self.lebar


# Class Lingkaran
class Lingkaran(BangunDatar):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def hitung_luas(self):
        return 3.14 * self.jari_jari ** 2


# Membuat object
bangun1 = Persegi(4)
bangun2 = PersegiPanjang(6, 3)
bangun3 = Lingkaran(7)

# Menggunakan Polymorphism
daftar_bangun = [bangun1, bangun2, bangun3]

for bangun in daftar_bangun:
    print("Luas =", bangun.hitung_luas())
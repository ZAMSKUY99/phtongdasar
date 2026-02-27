# Class Induk (Parent Class)
class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        print("Merk  :", self.merk)
        print("Tahun :", self.tahun)


# Class Anak (Child Class) - Mobil
class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info_mobil(self):
        print("\n=== INFO MOBIL ===")
        self.info()
        print("Jumlah Pintu :", self.jumlah_pintu)


# Class Anak (Child Class) - Motor
class Motor(Kendaraan):
    def __init__(self, merk, tahun, jenis):
        super().__init__(merk, tahun)
        self.jenis = jenis

    def info_motor(self):
        print("\n=== INFO MOTOR ===")
        self.info()
        print("Jenis :", self.jenis)


# Membuat object
mobil1 = Mobil("Toyota", 2022, 4)
motor1 = Motor("Honda", 2021, "Matic")

# Menampilkan informasi
mobil1.info_mobil()
motor1.info_motor()
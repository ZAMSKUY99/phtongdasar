import tkinter as tk
from tkinter import messagebox

def hitung_biaya():
    try:
        jam_masuk = int(entry_masuk.get())
        jam_keluar = int(entry_keluar.get())
        
        if jam_keluar <= jam_masuk:
            messagebox.showerror("Error", "Jam keluar harus lebih besar dari jam masuk!")
            return
        
        lama = jam_keluar - jam_masuk
        
        if kendaraan.get() == "Motor":
            tarif = 2000
        else:
            tarif = 5000
        
        total = lama * tarif
        
        label_lama.config(text=f"Lama Parkir: {lama} jam")
        label_total.config(text=f"Total Bayar: Rp {total}")
        
    except ValueError:
        messagebox.showerror("Error", "Masukkan jam dalam angka!")

def reset():
    entry_plat.delete(0, tk.END)
    entry_masuk.delete(0, tk.END)
    entry_keluar.delete(0, tk.END)
    kendaraan.set("Motor")
    label_lama.config(text="Lama Parkir: 0 jam")
    label_total.config(text="Total Bayar: Rp 0")

# Window
root = tk.Tk()
root.title("Program Parkir Sederhana")
root.geometry("400x450")

tk.Label(root, text="PROGRAM PARKIR", font=("Arial", 16, "bold")).pack(pady=10)

# Nomor Plat
tk.Label(root, text="Nomor Kendaraan").pack()
entry_plat = tk.Entry(root)
entry_plat.pack()

# Jenis Kendaraan
tk.Label(root, text="Jenis Kendaraan").pack()
kendaraan = tk.StringVar(value="Motor")

tk.Radiobutton(root, text="Motor (Rp 2000/jam)", variable=kendaraan, value="Motor").pack()
tk.Radiobutton(root, text="Mobil (Rp 5000/jam)", variable=kendaraan, value="Mobil").pack()

# Jam Masuk
tk.Label(root, text="Jam Masuk (0-24)").pack()
entry_masuk = tk.Entry(root)
entry_masuk.pack()

# Jam Keluar
tk.Label(root, text="Jam Keluar (0-24)").pack()
entry_keluar = tk.Entry(root)
entry_keluar.pack()

tk.Button(root, text="Hitung Biaya", command=hitung_biaya).pack(pady=10)

label_lama = tk.Label(root, text="Lama Parkir: 0 jam", font=("Arial", 12))
label_lama.pack()

label_total = tk.Label(root, text="Total Bayar: Rp 0", font=("Arial", 12))
label_total.pack()

tk.Button(root, text="Reset", command=reset, bg="red", fg="white").pack(pady=15)

root.mainloop()
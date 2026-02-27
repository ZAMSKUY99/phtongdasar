import tkinter as tk
from tkinter import messagebox

def hitung_total():
    try:
        harga = int(entry_harga.get())
        jumlah = int(entry_jumlah.get())
        total = harga * jumlah
        label_total.config(text=f"Total: Rp {total}")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")

def hitung_kembalian():
    try:
        harga = int(entry_harga.get())
        jumlah = int(entry_jumlah.get())
        bayar = int(entry_bayar.get())
        total = harga * jumlah
        
        if bayar < total:
            messagebox.showwarning("Peringatan", "Uang tidak cukup!")
        else:
            kembalian = bayar - total
            label_kembalian.config(text=f"Kembalian: Rp {kembalian}")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")

def reset():
    entry_nama.delete(0, tk.END)
    entry_harga.delete(0, tk.END)
    entry_jumlah.delete(0, tk.END)
    entry_bayar.delete(0, tk.END)
    label_total.config(text="Total: Rp 0")
    label_kembalian.config(text="Kembalian: Rp 0")

# Membuat window
root = tk.Tk()
root.title("Program Kasir Sederhana")
root.geometry("400x400")

# Judul
tk.Label(root, text="PROGRAM KASIR", font=("Arial", 16, "bold")).pack(pady=10)

# Input
tk.Label(root, text="Nama Barang").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

tk.Label(root, text="Harga Barang").pack()
entry_harga = tk.Entry(root)
entry_harga.pack()

tk.Label(root, text="Jumlah Beli").pack()
entry_jumlah = tk.Entry(root)
entry_jumlah.pack()

tk.Button(root, text="Hitung Total", command=hitung_total).pack(pady=5)

label_total = tk.Label(root, text="Total: Rp 0", font=("Arial", 12))
label_total.pack()

tk.Label(root, text="Uang Bayar").pack()
entry_bayar = tk.Entry(root)
entry_bayar.pack()

tk.Button(root, text="Hitung Kembalian", command=hitung_kembalian).pack(pady=5)

label_kembalian = tk.Label(root, text="Kembalian: Rp 0", font=("Arial", 12))
label_kembalian.pack()

tk.Button(root, text="Reset", command=reset, bg="red", fg="white").pack(pady=10)

root.mainloop()
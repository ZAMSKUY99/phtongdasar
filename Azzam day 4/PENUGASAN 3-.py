import tkinter as tk
from tkinter import messagebox

def simpan_data():
    nis = entry_nis.get()
    nama = entry_nama.get()
    kelas = entry_kelas.get()
    jurusan = entry_jurusan.get()
    
    if nis == "" or nama == "" or kelas == "" or jurusan == "":
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return
    
    data = f"NIS: {nis} | Nama: {nama} | Kelas: {kelas} | Jurusan: {jurusan}"
    listbox.insert(tk.END, data)
    reset()

def hapus_data():
    try:
        selected = listbox.curselection()
        listbox.delete(selected)
    except:
        messagebox.showerror("Error", "Pilih data yang ingin dihapus!")

def reset():
    entry_nis.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_kelas.delete(0, tk.END)
    entry_jurusan.delete(0, tk.END)

# Window
root = tk.Tk()
root.title("Program Data Siswa")
root.geometry("500x500")

tk.Label(root, text="PROGRAM DATA SISWA", font=("Arial", 16, "bold")).pack(pady=10)

# Input
tk.Label(root, text="NIS").pack()
entry_nis = tk.Entry(root)
entry_nis.pack()

tk.Label(root, text="Nama").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

tk.Label(root, text="Kelas").pack()
entry_kelas = tk.Entry(root)
entry_kelas.pack()

tk.Label(root, text="Jurusan").pack()
entry_jurusan = tk.Entry(root)
entry_jurusan.pack()

tk.Button(root, text="Simpan", command=simpan_data, bg="green", fg="white").pack(pady=5)
tk.Button(root, text="Hapus Data", command=hapus_data, bg="orange").pack(pady=5)
tk.Button(root, text="Reset", command=reset, bg="red", fg="white").pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=70)
listbox.pack(pady=10)

root.mainloop()
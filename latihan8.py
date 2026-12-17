import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

# Koneksi ke database MySQL
def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_mahasiswa",
        port=3306
    )

# Fungsi Simpan Data
def simpan():
    nim = entry_nim.get().strip()
    nama = entry_nama.get().strip()
    prodi = entry_prodi.get().strip()
    semester = combo_semester.get().strip()

    if nim == "" or nama == "" or prodi == "" or semester == "":
        messagebox.showwarning("Peringatan", "NIM, Nama, Prodi, dan Semester harus diisi!")
        return

    try:
        db = koneksi()
        cursor = db.cursor()
        sql = "INSERT INTO mahasiswa (nim, nama, prodi, semester) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nim, nama, prodi, int(semester)))
        db.commit()
        db.close()
        messagebox.showinfo("Informasi", "Data berhasil disimpan!")
        bersih()
        tampilkan()
    except mysql.connector.Error as error:
        messagebox.showerror("Error", str(error))

# Fungsi Tampilkan Data
def tampilkan():
    try:
        db = koneksi()
        cursor = db.cursor()
        cursor.execute("SELECT nim, nama, prodi, semester FROM mahasiswa")
        data = cursor.fetchall()

        hasil.delete("1.0", tk.END)
        for mhs in data:
            hasil.insert(tk.END, "NIM      : " + str(mhs[0]) + "\n")
            hasil.insert(tk.END, "Nama     : " + str(mhs[1]) + "\n")
            hasil.insert(tk.END, "Prodi    : " + str(mhs[2]) + "\n")
            hasil.insert(tk.END, "Semester : " + str(mhs[3]) + "\n")
            hasil.insert(tk.END, "-------------------\n")

        db.close()
    except mysql.connector.Error as error:
        messagebox.showerror("Error", str(error))

# Fungsi Bersihkan Input
def bersih():
    entry_nim.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_prodi.delete(0, tk.END)
    combo_semester.set("")

# Membuat Jendela Aplikasi
root = tk.Tk()
root.title("Aplikasi Data Mahasiswa")
root.geometry("400x580")

# Judul
tk.Label(root, text="DATA MAHASISWA", font=("Arial", 14, "bold")).pack(pady=15)

# Input NIM
tk.Label(root, text="NIM").pack()
entry_nim = tk.Entry(root, width=35)
entry_nim.pack(pady=5)

# Input Nama
tk.Label(root, text="Nama Mahasiswa").pack()
entry_nama = tk.Entry(root, width=35)
entry_nama.pack(pady=5)

# Input Prodi
tk.Label(root, text="Prodi").pack()
entry_prodi = tk.Entry(root, width=35)
entry_prodi.pack(pady=5)

# Input Semester
tk.Label(root, text="Semester").pack()
combo_semester = ttk.Combobox(root, values=[1, 2, 3, 4, 5, 6, 7, 8], width=32, state="readonly")
combo_semester.pack(pady=5)

# Tombol-tombol
tk.Button(root, text="Simpan Data", command=simpan, width=20).pack(pady=5)
tk.Button(root, text="Tampilkan Data", command=tampilkan, width=20).pack(pady=5)
tk.Button(root, text="Bersihkan", command=bersih, width=20).pack(pady=5)

# Area Hasil
tk.Label(root, text="Daftar Mahasiswa", font=("Arial", 11, "bold")).pack(pady=10)
hasil = tk.Text(root, width=40, height=12)
hasil.pack(pady=5)

root.mainloop()

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
from mysql.connector import Error


# Koneksi database
def koneksi_database():
    try:
        koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_mahasiswa",
            port=3306
        )

        if koneksi.is_connected():
            return koneksi

    except Error as e:
        print("Koneksi database gagal:", e)

    return None


# Simpan data mahasiswa
def simpan():
    nim = entry_nim.get()
    nama = entry_nama.get()
    prodi = entry_prodi.get()
    semester = entry_semester.get()

    if nim == "" or nama == "" or prodi == "" or semester == "":
        messagebox.showwarning(
            "Peringatan",
            "Semua data harus diisi!"
        )
        return

    db = koneksi_database()

    if db:
        cursor = db.cursor()
        sql = """
        INSERT INTO mahasiswa (nim, nama, prodi, semester)
        VALUES (%s, %s, %s, %s)
        """

        data = (nim, nama, prodi, semester)

        try:
            cursor.execute(sql, data)
            db.commit()

            messagebox.showinfo(
                "Sukses",
                "Data mahasiswa berhasil disimpan!"
            )

            tampilkan()
            bersihkan()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", str(err))

        finally:
            cursor.close()
            db.close()


# Menampilkan data mahasiswa
def tampilkan():
    for item in tabel.get_children():
        tabel.delete(item)

    db = koneksi_database()

    if db:
        cursor = db.cursor()
        cursor.execute(
            "SELECT nim, nama, prodi, semester FROM mahasiswa"
        )

        for data in cursor.fetchall():
            tabel.insert("", tk.END, values=data)

        cursor.close()
        db.close()


# Membersihkan input
def bersihkan():
    entry_nim.delete(0, tk.END)
    entry_nama.delete(0, tk.END)
    entry_prodi.delete(0, tk.END)
    entry_semester.delete(0, tk.END)


# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Data Mahasiswa")
root.geometry("650x500")


# Judul
judul = tk.Label(
    root,
    text="INPUT DATA MAHASISWA",
    font=("Arial", 16, "bold")
)
judul.pack(pady=10)


# Form input
frame = tk.Frame(root)
frame.pack(pady=10)


tk.Label(frame, text="NIM").grid(row=0, column=0, padx=10, pady=5)
entry_nim = tk.Entry(frame, width=30)
entry_nim.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Nama").grid(row=1, column=0, padx=10, pady=5)
entry_nama = tk.Entry(frame, width=30)
entry_nama.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Prodi").grid(row=2, column=0, padx=10, pady=5)
entry_prodi = tk.Entry(frame, width=30)
entry_prodi.grid(row=2, column=1, pady=5)

tk.Label(frame, text="Semester").grid(row=3, column=0, padx=10, pady=5)
entry_semester = tk.Entry(frame, width=30)
entry_semester.grid(row=3, column=1, pady=5)


# Tombol
tk.Button(
    root,
    text="Simpan",
    command=simpan
).pack(pady=5)

tk.Button(
    root,
    text="Bersihkan",
    command=bersihkan
).pack(pady=5)


# Tabel data mahasiswa
tabel = ttk.Treeview(
    root,
    columns=("NIM", "Nama", "Prodi", "Semester"),
    show="headings"
)

tabel.heading("NIM", text="NIM")
tabel.heading("Nama", text="Nama")
tabel.heading("Prodi", text="Prodi")
tabel.heading("Semester", text="Semester")

tabel.pack(pady=15, fill=tk.BOTH, expand=True)


# Menampilkan data saat program dibuka
tampilkan()

root.mainloop()

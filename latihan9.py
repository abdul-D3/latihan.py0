
import tkinter as tk
from tkinter import ttk, messagebox

# ==========================================
# APLIKASI INPUT DATA MAHASISWA
# Menggunakan Python Tkinter
# ==========================================

# Membuat jendela utama
root = tk.Tk()
root.title("Aplikasi Input Data Mahasiswa")
root.geometry("750x550")
root.resizable(False, False)
root.configure(bg="#EAF2F8")

# Variabel input
nim_var = tk.StringVar()
nama_var = tk.StringVar()
prodi_var = tk.StringVar()
semester_var = tk.StringVar()


# ==========================================
# JUDUL APLIKASI
# ==========================================

judul = tk.Label(
    root,
    text="APLIKASI DATA MAHASISWA",
    font=("Arial", 18, "bold"),
    bg="#154360",
    fg="white",
    pady=15
)
judul.pack(fill="x")

subjudul = tk.Label(
    root,
    text="Form Input Data Mahasiswa",
    font=("Arial", 11),
    bg="#EAF2F8",
    fg="#154360"
)
subjudul.pack(pady=10)


# ==========================================
# FRAME FORM INPUT
# ==========================================

frame_form = tk.LabelFrame(
    root,
    text="Input Data Mahasiswa",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8",
    padx=15,
    pady=15
)
frame_form.pack(padx=20, pady=5, fill="x")


# Input NIM
tk.Label(
    frame_form,
    text="NIM",
    font=("Arial", 10),
    bg="#EAF2F8"
).grid(row=0, column=0, sticky="w", pady=8)

entry_nim = tk.Entry(
    frame_form,
    textvariable=nim_var,
    font=("Arial", 10),
    width=45
)
entry_nim.grid(row=0, column=1, pady=8, padx=15)


# Input Nama
tk.Label(
    frame_form,
    text="Nama Mahasiswa",
    font=("Arial", 10),
    bg="#EAF2F8"
).grid(row=1, column=0, sticky="w", pady=8)

entry_nama = tk.Entry(
    frame_form,
    textvariable=nama_var,
    font=("Arial", 10),
    width=45
)
entry_nama.grid(row=1, column=1, pady=8, padx=15)


# Input Program Studi
tk.Label(
    frame_form,
    text="Program Studi",
    font=("Arial", 10),
    bg="#EAF2F8"
).grid(row=2, column=0, sticky="w", pady=8)

entry_prodi = tk.Entry(
    frame_form,
    textvariable=prodi_var,
    font=("Arial", 10),
    width=45
)
entry_prodi.grid(row=2, column=1, pady=8, padx=15)


# Input Semester
tk.Label(
    frame_form,
    text="Semester",
    font=("Arial", 10),
    bg="#EAF2F8"
).grid(row=3, column=0, sticky="w", pady=8)

entry_semester = tk.Entry(
    frame_form,
    textvariable=semester_var,
    font=("Arial", 10),
    width=45
)
entry_semester.grid(row=3, column=1, pady=8, padx=15)


# ==========================================
# FUNGSI SIMPAN DATA
# ==========================================

def simpan_data():
    nim = nim_var.get().strip()
    nama = nama_var.get().strip()
    prodi = prodi_var.get().strip()
    semester = semester_var.get().strip()

    # Validasi input
    if nim == "" or nama == "" or prodi == "" or semester == "":
        messagebox.showwarning(
            "Peringatan",
            "Semua data harus diisi!"
        )
        return

    # Memeriksa NIM duplikat
    for item in tabel.get_children():
        data = tabel.item(item, "values")

        if data[0] == nim:
            messagebox.showerror(
                "Error",
                "NIM sudah terdaftar!"
            )
            return

    # Menambahkan data ke tabel
    tabel.insert(
        "",
        "end",
        values=(nim, nama, prodi, semester)
    )

    messagebox.showinfo(
        "Berhasil",
        "Data mahasiswa berhasil disimpan!"
    )

    kosongkan_input()


# ==========================================
# FUNGSI KOSONGKAN INPUT
# ==========================================

def kosongkan_input():
    nim_var.set("")
    nama_var.set("")
    prodi_var.set("")
    semester_var.set()
    entry_nim.focus()


# ==========================================
# FUNGSI HAPUS DATA
# ==========================================

def hapus_data():
    pilihan = tabel.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih data yang akan dihapus!"
        )
        return

    konfirmasi = messagebox.askyesno(
        "Konfirmasi",
        "Apakah data mahasiswa akan dihapus?"
    )

    if konfirmasi:
        for item in pilihan:
            tabel.delete(item)

        messagebox.showinfo(
            "Berhasil",
            "Data berhasil dihapus!"
        )


# ==========================================
# FRAME TOMBOL
# ==========================================

frame_tombol = tk.Frame(
    root,
    bg="#EAF2F8"
)
frame_tombol.pack(pady=12)

btn_simpan = tk.Button(
    frame_tombol,
    text="SIMPAN DATA",
    font=("Arial", 10, "bold"),
    bg="#229954",
    fg="white",
    width=15,
    command=simpan_data
)
btn_simpan.grid(row=0, column=0, padx=5)

btn_kosong = tk.Button(
    frame_tombol,
    text="KOSONGKAN",
    font=("Arial", 10, "bold"),
    bg="#2874A6",
    fg="white",
    width=15,
    command=kosongkan_input
)
btn_kosong.grid(row=0, column=1, padx=5)

btn_hapus = tk.Button(
    frame_tombol,
    text="HAPUS DATA",
    font=("Arial", 10, "bold"),
    bg="#C0392B",
    fg="white",
    width=15,
    command=hapus_data
)
btn_hapus.grid(row=0, column=2, padx=5)


# ==========================================
# TABEL DATA MAHASISWA
# ==========================================

frame_tabel = tk.LabelFrame(
    root,
    text="Daftar Data Mahasiswa",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8",
    padx=10,
    pady=10
)
frame_tabel.pack(padx=20, pady=5, fill="both", expand=True)

kolom = ("nim", "nama", "prodi", "semester")

tabel = ttk.Treeview(
    frame_tabel,
    columns=kolom,
    show="headings",
    height=8
)

tabel.heading("nim", text="NIM")
tabel.heading("nama", text="NAMA MAHASISWA")
tabel.heading("prodi", text="PROGRAM STUDI")
tabel.heading("semester", text="SEMESTER")

tabel.column("nim", width=110, anchor="center")
tabel.column("nama", width=200, anchor="w")
tabel.column("prodi", width=200, anchor="w")
tabel.column("semester", width=100, anchor="center")

tabel.pack(fill="both", expand=True)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="Aplikasi Data Mahasiswa | Python Tkinter",
    font=("Arial", 9),
    bg="#154360",
    fg="white",
    pady=8
)
footer.pack(fill="x", side="bottom")


# Menjalankan aplikasi
entry_nim.focus()
root.mainloop()

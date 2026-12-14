# ==========================================
# PROGRAM LIST DAN TUPLE PYTHON
# Pertemuan 8 - Pemrograman Python
# Studi Kasus: Pengelolaan Barang Toko
# ==========================================

# 1. TUPLE
# Menyimpan informasi toko
data_toko = ("Toko Maju Jaya", "Palembang", 2026)

# 2. LIST
# Menyimpan daftar nama barang dan harga
nama_barang = ["Laptop", "Mouse", "Keyboard", "Monitor"]
harga_barang = [5000000, 150000, 250000, 1800000]
# Menampilkan informasi toko
print("===================================")
print(" INFORMASI TOKO")
print("===================================")
print("Nama Toko :", data_toko[0])
print("Alamat Toko :", data_toko[1])
print("Tahun Berdiri :", data_toko[2])

# 3. Menampilkan daftar barang
print("\n===================================")
print(" DAFTAR BARANG")
print("===================================")

for i in range(len(nama_barang)):
    print(f"{i+1}. {nama_barang[i]} - Rp {harga_barang[i]:,}")

for i in range(len(nama_barang)):
    print(f"{i+1}. {nama_barang[i]} - Rp {harga_barang[i]:,}")   

# 4. Menambahkan barang baru ke List
print("\n=== TAMBAH BARANG ===")

nama_baru = input("Masukkan nama barang: ")
harga_baru = int(input("Masukkan harga barang: "))

nama_barang.append(nama_baru)
harga_barang.append(harga_baru)

print("Barang berhasil ditambahkan!")

# 5. Menghapus barang berdasarkan nama
print("\n=== HAPUS BARANG ===")

hapus = input("Masukkan nama barang yang dihapus: ")

if hapus in nama_barang:
    posisi = nama_barang.index(hapus)

    nama_barang.pop(posisi)
    harga_barang.pop(posisi)

    print("Barang berhasil dihapus!")
else:
    print("Barang tidak ditemukan!")

# 6. Menampilkan daftar barang setelah perubahan
print("\n===================================")
print(" DAFTAR BARANG TERBARU")
print("===================================")  

for i in range(len(nama_barang)):
    print(f"{i+1}. {nama_barang[i]} - Rp {harga_barang[i]:,}")

# 7. Menghitung total harga barang
total = sum(harga_barang)

print("\n=====================================")
print("     TOTAL HARGA BARANG")
print("=====================================")
print("Jumlah jenis barang :", len(nama_barang))
print("Total harga         : Rp", total)
print("=====================================")

# 8. Mengakses data List berdasarkan indeks
print("\nBarang pertama :", nama_barang[0])
print("Harga pertama  : Rp", harga_barang[0])

# 9. Mengakses data Tuple
print("\nInformasi toko:", data_toko)
print("Nama toko:", data_toko[0])

print("\nProgram selesai.")

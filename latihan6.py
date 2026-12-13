# ============================================
# PROGRAM FUNGSI DAN MODULARISASI PYTHON
# Pertemuan 6 - Pemrograman Python
# Studi Kasus: Perhitungan Nilai Mahasiswa
# ============================================

# FUNGSI 1: Input data mahasiswa
def input_data():
    print("=== INPUT DATA MAHASISWA ===")
    nama = input("Masukkan nama mahasiswa: ")
    tugas = float(input("Masukkan nilai tugas: "))
    uts = float(input("Masukkan nilai UTS: "))
    uas = float(input("Masukkan nilai UAS: "))
    return nama, tugas, uts, uas

# FUNGSI 2: Menghitung nilai akhir
def hitung_nilai(tugas, uts, uas):
    nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)
    return nilai_akhir

# FUNGSI 3: Menentukan grade
def tentukan_grade(nilai):
 if nilai >= 85:
  return "A"
 elif nilai >= 75:
  return "B"
 elif nilai >= 65:
  return "C"
 elif nilai >= 50:
  return "D"
 else:
  return "E" 

# FUNGSI 4: Menentukan status kelulusan
def status_kelulusan(nilai):
 if nilai >= 60:
  return "LULUS"
 else:
  return "TIDAK LULUS" 

# FUNGSI 5: Menampilkan hasil
def tampilkan_hasil(nama, nilai, grade, status):
    print("\n================================")
    print(" HASIL NILAI MAHASISWA")
    print("================================")
    print("Nama mahasiswa :", nama)
    print("Nilai akhir :", round(nilai, 2))
    print("Grade :", grade)
    print("Status :", status)
    print("================================")

# PROGRAM UTAMA
def main():
    nama, tugas, uts, uas = input_data()
    nilai = hitung_nilai(tugas, uts, uas)
    grade = tentukan_grade(nilai)
    status = status_kelulusan(nilai)
    tampilkan_hasil(nama, nilai, grade, status)

# Menjalankan program utama
main()    
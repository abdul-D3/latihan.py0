# =================================================
# PROGRAM PERCABANGAN PYTHON
# Pertemuan 4 - Pemrograman Python
# Materi: if, if-else, if-elif-else,
#    nested if, dan kondisi majemuk
# =================================================

print("===================================")
print(" PROGRAM SELEKSI MAHASISWA")
print("===================================")

# Input data mahasiswa
nama = input("Masukkan nama mahasiswa: ")
nilai = float(input("Masukkan nilai akhir (0-100): "))
kehadiran = float(input("Masukkan persentase kehadiran (0-100): "))

# 1. Percabangan if
print("\n1. PERCABANGAN IF")
if nilai >= 80:
 print("Mahasiswa memperoleh nilai sangat baik.")

# 2. Percabangan if-else
print("\n2. PERCABANGAN IF-ELSE")
if nilai >= 60:
 print("Mahasiswa memenuhi batas nilai minimum.")
else:
 print("Mahasiswa belum memenuhi batas nilai minimum.")


# 3. Percabangan if-elif-else
print("\n3. PERCABANGAN IF-ELIF-ELSE")
if nilai >= 85:
   grade = "A"
if nilai >= 75:
   grade = "B"
if nilai >= 65:
   grade = "C"
if nilai >= 50:
   grade = "D"
else:   
   grade = "E"

print("Grade mahasiswa:", grade)   

# 4. Nested if (if di dalam if)
print("\n4. NESTED IF")
if nilai >= 60:
 if kehadiran >= 75:
    print("Mahasiswa memenuhi syarat kelulusan.")
 else:
    print("Nilai mencukupi, tetapi kehadiran kurang.")
else:
  print("Nilai belum mencukupi untuk lulus.")

# 5. Kondisi majemuk menggunakan and dan or
print("\n5. KONDISI MAJEMUK")
if nilai >= 60 and kehadiran >= 75:
   print("Status akademik: LULUS")
elif nilai >= 60 and kehadiran < 75:
    print("Status akademik: TIDAK LULUS karena kehadiran.")
else:
    print("Status akademik: TIDAK LULUS karena nilai.")

# Contoh penggunaan operator or
if nilai >= 85 or kehadiran >= 95:
    print("Mahasiswa memiliki nilai atau kehadiran unggul.")  

# Menampilkan ringkasan
print("\n==============================================")
print("     RIINGKASAN HASIL")    
print("==============================================")
print("Nama mahasiswa :", nama)
print("Nilai akhir :", nilai)
print("Kehadiran :", kehadiran, "%")
print("Grade    :", grade)
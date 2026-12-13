# ============================================
# PROGRAM OPERATOR DAN EKSPRESI PYTHON
# Pertemuan 3 - Pemrograman Python
# ============================================

print("=== PROGRAM EVALUASI NILAI MAHASISWA ===")

# Input data
nama = input("Masukkan nama mahasiswa: ")
tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))

# --------------------------------------------
# 1. OPERATOR ARITMATIKA
# --------------------------------------------
total = tugas + uts + uas
rata_rata = total / 3
selisih = uas - tugas
nilai_ganda = tugas * 2
sisa_bagi = int(total) % 2

print("\n1. OPERATOR ARITMATIKA")
print("Total nilai :", total)
print("Rata-rata nilai :", rata_rata)
print("Selisih UAS-Tugas :", selisih)
print("Nilai tugas x 2 :", nilai_ganda)
print("Sisa total dibagi 2:", sisa_bagi)

# --------------------------------------------
# 2. OPERATOR ASSIGNMENT
# --------------------------------------------
bonus = 0
bonus += 5
bonus *= 2

print("\n2. OPERATOR ASSIGNMENT")
print("Nilai bonus :", bonus)

# --------------------------------------------
# 3. OPERATOR PERBANDINGAN
# --------------------------------------------
print("\n3. OPERATOR PERBANDINGAN")
print("Rata-rata >= 60 :", rata_rata >= 60)
print("Rata-rata == 100 :", rata_rata == 100)
print("Tugas < UTS :", tugas < uts)
print("UTS != UAS :", uts != uas)

# --------------------------------------------
# 4. OPERATOR LOGIKA
# --------------------------------------------
lulus = rata_rata >= 60 and uas >= 50
remedial = rata_rata < 60 or uas < 50
belum_lulus = not lulus

print("\n4. OPERATOR LOGIKA")
print("Memenuhi syarat lulus :", lulus)
print("Perlu remedial :", remedial)
print("Belum lulus :", belum_lulus)

# --------------------------------------------
# 5. OPERATOR IDENTITAS
# --------------------------------------------
status1 = None
status2 = None
status3 = "Aktif"

print("\n5. OPERATOR IDENTITAS")
print("status1 is status2 :", status1 is status2)
print("status1 is not status3 :", status1 is not status3)

# --------------------------------------------
# 6. OPERATOR KEANGGOTAAN
# --------------------------------------------
mata_kuliah = ["Python", "Basis Data", "Jaringan"]

print("\n6. OPERATOR KEANGGOTAAN")
print("'Python' in mata_kuliah :", "Python" in mata_kuliah)
print("'Java' in mata_kuliah :", "Java" in mata_kuliah)
print("'Java' not in mata_kuliah :", "Java" not in mata_kuliah)

# --------------------------------------------
# 7. PRIORITAS OPERATOR
# --------------------------------------------
hasil1 = 10 + 5 * 2
hasil2 = (10 + 5) * 2
hasil3 = 20 / 5 + 2 ** 2

print("\n7. PRIORITAS OPERATOR")
print("10 + 5 * 2 =", hasil1)
print("(10 + 5) * 2 =", hasil2)
print("20 / 5 + 2 ** 2 =", hasil3)

# --------------------------------------------
# 8. EKSPRESI PYTHON
# --------------------------------------------
nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

print("\n8. EKSPRESI PYTHON")
print("Nama mahasiswa :", nama)
print("Nilai akhir :", nilai_akhir)

# Menentukan status berdasarkan ekspresi
if nilai_akhir >= 60 and uas >= 50:
 print("Status akhir : LULUS")
else:
 print("Status akhir : BELUM LULUS")

print("\n=== PROGRAM SELESAI ===")


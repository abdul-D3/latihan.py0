# ============================================
# PROGRAM PERULANGAN PYTHON
# Pertemuan 5 - Pemrograman Python
# Materi: for, while, break, continue
# ============================================
print("====================================")
print(" PROGRAM PENGOLAHAN NILAI")
print("====================================")

while True:
    print("\nMENU PROGRAM")
    print("1. Input dan hitung nilai mahasiswa")
    print("2. Keluar")
    pilihan = input("Pilih menu (1/2): ")

    # BREAK: menghentikan perulangan while
    if pilihan == "2":
        print("Program selesai. Terima kasih!")
        break

    if pilihan != "1":
        print("Pilihan tidak valid. Silakan coba lagi.")
        continue

    # Input jumlah mahasiswa
    jumlah = int(input("Masukkan jumlah mahasiswa: "))

    if jumlah <= 0:
        print("Jumlah mahasiswa harus lebih dari 0.")
        continue

    total_nilai = 0
    jumlah_valid = 0

    # FOR: mengulang input nilai mahasiswa
    for i in range(1, jumlah + 1):
        print(f"\nMahasiswa ke-{i}")
        nilai = float(input("Masukkan nilai (0-100): "))

        # CONTINUE: melewati nilai yang tidak valid
        if nilai < 0 or nilai > 100:
            print("Nilai tidak valid! Data ini dilewati.")
            continue

        total_nilai += nilai
        jumlah_valid += 1

        if nilai >= 60:
            print("Status: LULUS")
        else:
            print("Status: BELUM LULUS")

    # Menampilkan hasil perhitungan
    print("\n========== HASIL PENGOLAHAN ==========")
    print("Jumlah data yang valid:", jumlah_valid)

    if jumlah_valid > 0:
        rata_rata = total_nilai / jumlah_valid
        print("Total nilai     :", total_nilai)
        print("Rata-rata nilai :", round(rata_rata, 2))
    else:
        print("Tidak ada nilai valid yang dapat dihitung.")

    print("======================================")
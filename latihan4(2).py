# ============================================
# PROGRAM PEMBELIAN BARANG DAN DISKON
# Pertemuan 4 - Percabangan Python
# ============================================

print("========================================")
print(" TOKO MAJU JAYA")
print(" PROGRAM PEMBELIAN BARANG")
print("========================================")

# Input data pembelian
nama = input("Nama pelanggan: ")
nama_barang = input("Nama barang: ")
harga = float(input("Harga satuan barang (Rp): "))
jumlah = int(input("Jumlah barang yang dibeli: "))
member = input("Apakah pelanggan member? (ya/tidak): ").lower()

# Menghitung total pembelian
total = harga * jumlah

print("\n========== RINCIAN PEMBELIAN ==========")
print("Nama pelanggan :", nama)
print("Nama barang :", nama_barang)
print("Harga satuan : Rp", harga)
print("Jumlah barang :", jumlah)
print("Total awal : Rp", total)

# 1. IF
print("\n1. PROMO PEMBELIAN")
if total >= 100000:
   print("Selamat! Anda memenuhi syarat promo toko.")

# 2. IF-ELSE
print("\n2. STATUS DISKON")
if total >= 100000:
  print("Pembelian memenuhi syarat minimum diskon.")
else:
  print("Maaf, pembelian belum memenuhi syarat diskon.")   

# 3. IF-ELIF-ELSE
print("\n3. DISKON BERDASARKAN TOTAL PEMBELIAN")
if total >= 500000:
   diskon_persen = 20
elif total >= 300000:
   diskon_persen = 15
elif total >= 100000:
     diskon_persen = 10
else:
     diskon_persen = 0

print("Diskon dasar:", diskon_persen, "%")  

# 4. NESTED IF
print("\n4. DISKON TAMBAHAN MEMBER")
diskon_member = 0

if member == "ya":
   if total >= 300000:
      diskon_member = 5
      print("Member mendapat tambahan diskon 5%.")
   else:
    print("Member belum memenuhi syarat diskon tambahan.")
else:
 print("Pelanggan bukan member.")

# 5. KONDISI MAJEMUK
print("\n5. PEMERIKSAAN PROMO")
if member == "ya" and total >= 300000:
 print("Promo member berlaku.")
elif total >= 100000 or member == "ya":
 print("Pelanggan mendapat informasi promo khusus.")
else:
 print("Tidak ada promo tambahan.")

# Menghitung diskon akhir
diskon_persen += diskon_member
# Membatasi total diskon maksimal 25%
if diskon_persen > 25:
   diskon_persen = 25
   
potongan = total * diskon_persen / 100
total_bayar = total - potongan

# Menampilkan hasil akhir
print("\n========================================")
print(" STRUK PEMBELIAN")
print("========================================")
print("Nama pelanggan :", nama)
print("Nama barang :", nama_barang)
print("Total awal : Rp", format(total, ",.0f"))
print("Diskon :", diskon_persen, "%")
print("Potongan : Rp", format(potongan, ",.0f"))
print("Total bayar : Rp", format(total_bayar, ",.0f"))
print("========================================")
print("Terima kasih telah berbelanja!")
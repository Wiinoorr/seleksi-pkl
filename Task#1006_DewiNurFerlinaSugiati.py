# ============================================
# Program Peminjaman Buku Perpustakaan
# Nama  : Dewi Nur Ferlina Sugiati
# File  : Task#1006_DewiNurFerlinaSugiati.py
# ============================================

# ---------- INPUT DATA ----------
nama = input("Nama: ")

status = input("Status member: ").lower()
while status not in ["silver", "gold", "platinum"]:
    print("Status tidak valid!")
    status = input("Masukkan status member: ").lower()

judul_buku = input("Judul buku: ")

kategori = input("Kategori buku: ").lower()
while kategori not in ["fiksi", "nonfiksi", "referensi"]:
    print("Kategori tidak valid!")
    kategori = input("Masukkan kategori buku: ").lower()

# ---------- INPUT HARI ----------
hari_pinjam = 19                 # 19 Januari → hari ke-19
hari_seharusnya = 27             # 27 Januari → hari ke-27
hari_aktual = 31 + 10            # 10 Februari → hari ke-41

# ---------- HITUNG KETERLAMBATAN ----------
keterlambatan = hari_aktual - hari_seharusnya
if keterlambatan < 0:
    keterlambatan = 0

# ---------- TENTUKAN DENDA PER HARI ----------
if status == "silver":
    denda_per_hari = 5000
elif status == "gold":
    denda_per_hari = 3000
else:
    denda_per_hari = 0

# ---------- HITUNG DENDA ----------
total_denda = keterlambatan * denda_per_hari

# Tambahan 50% jika buku referensi dan terlambat
if keterlambatan > 0 and kategori == "referensi":
    total_denda += total_denda * 0.5

# ---------- CEK STATUS MEMBER ----------
status_member = "Aktif"
if total_denda > 100000:
    status_member = "Suspend"

# ---------- DAFTAR BUKU (LOOP) ----------
daftar_buku = ["Harry Potter", "Laskar Pelangi", "Dilan 1990"]

print("\nDaftar Buku Perpustakaan:")
for buku in daftar_buku:
    print("-", buku)

# ---------- OUTPUT LAPORAN ----------
print("\n=== LAPORAN PEMINJAMAN ===")
print(f"Nama Peminjam        : {nama} (Member {status.capitalize()})")
print(f"Judul Buku          : {judul_buku} ({kategori.capitalize()})")
print(f"Tanggal Peminjaman     : Hari ke-{hari_pinjam}")
print(f"Tanggal Pengembalian Seharusnya    : Hari ke-{hari_seharusnya}")
print(f"Tanggal Pengembalian Aktual   : Hari ke-{hari_aktual}")
print(f"Keterlambatan       : {keterlambatan} hari")

if keterlambatan > 0:
    print(f"Denda               : {keterlambatan} x Rp {denda_per_hari:,} = Rp {int(total_denda):,}")
else:
    print("Denda               : Gratis")

print(f"Status Member       : {status_member}")

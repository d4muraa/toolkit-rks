# Nama  : DAFFA MURTADHA
# Nim   : 43326111039
# Kelas : 1B MALAM

import hashlib
import os.path


# Soal 3
# Menangani berkas yang tidak ada, diterapkan saat program memuat data (ports.txt)
def muat_ports(nama_berkas):
    valid = []
    dilewati = []
    try:
        with open(nama_berkas, "r") as f:
            for baris in f:
                baris = baris.strip()
                try:
                    port = int(baris)
                except ValueError:
                    dilewati.append(baris)
                    continue
                if 1 <= port <= 65535:
                    valid.append(port)
                else:
                    dilewati.append(baris)
    except FileNotFoundError:
        print(nama_berkas, "tidak ada, mulai dengan data kosong.")
    return valid, dilewati


# Soal 1
# Fungsi hash berkas (dari Pekan IX), dipakai pilihan "3. Cek integritas berkas"
def hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Buat ports.txt contoh (isi seperti contoh di soal)
with open("ports.txt", "w") as f:
    f.write("22\n")
    f.write("80\n")
    f.write("http\n")
    f.write("443\n")
    f.write("70000\n")
    f.write("3389\n")

ports_valid, ports_dilewati = muat_ports("ports.txt")

while True:
    print()
    print("1. Validasi port")
    print("2. Simpan port valid ke valid.txt")
    print("3. Cek integritas berkas")
    print("0. Keluar")
    pilihan = input("Pilih [1/2/3/0]: ").strip()

    # Soal 1
    if pilihan == "1":
        if not ports_valid and not ports_dilewati:
            print("Belum ada port untuk dicek.")
        else:
            print("Port valid:", ports_valid)
            for d in ports_dilewati:
                print("Dilewati:", d)

    elif pilihan == "2":
        if not ports_valid:
            print("Belum ada port untuk disimpan.")
        else:
            with open("valid.txt", "w") as out:
                for p in ports_valid:
                    out.write(str(p) + "\n")
            print("Disimpan ke valid.txt:", ports_valid)

    # Soal 1 (pilihan baru: cek integritas berkas pakai hash)
    elif pilihan == "3":
        nama = input("Nama berkas: ").strip()

        if not os.path.isfile(nama):
            print(nama, "tidak ditemukan.")
            continue

        hash_sekarang = hash_berkas(nama)
        nama_baseline = "baseline-" + nama

        if not os.path.isfile(nama_baseline):
            with open(nama_baseline, "w") as f:
                f.write(hash_sekarang + "\n")
            print("Baseline disimpan ke", nama_baseline)
        else:
            with open(nama_baseline, "r") as f:
                hash_baseline = f.read().strip()
            if hash_sekarang == hash_baseline:
                print("AMAN:", nama, "tidak berubah")
            else:
                print("PERINGATAN:", nama, "berubah!")

    elif pilihan == "0":
        break

    else:
        print("Pilihan tidak ada, pilih 1/2/3/0.")
# Topik: Sistem Pemesanan Coffeeshop Tomoro
import datetime

# Format daftar_menu: [Nama Minuman, Harga]
daftar_menu = [
    ["Tomoro Aren Latte", 22000],
    ["Caffe Americano", 18000],
    ["Matcha Latte", 25000],
    ["Caramel Macchiato", 26000],
    ["Chocolate", 24000],
]

# Format data_pesanan: [ID Pesanan, Nama Pelanggan, Nama Menu, Jumlah, Total Harga]
data_pesanan = [
    ["TMR001", "Andi", "Tomoro Aren Latte", 2, 44000],
    ["TMR002", "Budi", "Caffe Americano", 1, 18000],
    ["TMR003", "Citra", "Matcha Latte", 3, 75000],
]

# Penanda nomor ID otomatis berikutnya
nomor_id = 4

# FUNGSI CREATE (TAMBAH & BAYAR PESANAN)
def create():
    global nomor_id
    print("\n=== TAMBAH PESANAN BARU ===")
    while True:
        nama_pelanggan = input("Nama Pelanggan: ")
        if nama_pelanggan.strip():
            break
        else:
            print("Nama pelanggan tidak boleh kosong.")

    # daftar menu Tomoro Coffee
    print("\nDaftar Menu Tomoro Coffee:")
    for i in range(len(daftar_menu)):
        print(f"{i + 1}. {daftar_menu[i][0]} - Rp{daftar_menu[i][1]}")

    # Validasi input pilihan menu dengan try-except
    while True:
        try:
            pilih = int(input("Pilih nomor menu (1-5): "))
            if 1 <= pilih <= len(daftar_menu):
                break
            else:
                print("Nomor menu tidak tersedia, pilih 1 sampai 5.")
        except ValueError:
            print("Input salah! Harap masukkan angka.")

    menu_dipilih = daftar_menu[pilih - 1][0]
    harga_satuan = daftar_menu[pilih - 1][1]

    # Validasi input jumlah pesanan dengan try-except
    while True:
        try:
            jumlah = int(input("Jumlah pesanan: "))
            if jumlah > 0:
                break
            else:
                print("Jumlah pesanan harus lebih dari 0.")
        except ValueError:
            print("Input salah! Harap masukkan bilangan bulat.")

    total_harga = harga_satuan * jumlah
    print(f"Total yang harus dibayar: Rp{total_harga}")

    # Proses penyelesaian pembayaran
    while True:
        try:
            uang_bayar = int(input("Masukkan uang pembayaran: Rp"))
            if uang_bayar >= total_harga:
                break
            else:
                print("Uang pembayaran kurang! Masukkan nominal yang cukup.")
        except ValueError:
            print("Input salah! Harap masukkan angka.")

    kembalian = uang_bayar - total_harga
    id_pesanan = f"TMR{nomor_id:03d}"
    nomor_id = nomor_id + 1

    # Simpan ke dalam list 2D data_pesanan
    data_pesanan.append([id_pesanan, nama_pelanggan, menu_dipilih, jumlah, total_harga])
    waktu_pesanan = datetime.datetime.now()
    tanggal_struck = waktu_pesanan.strftime("%d-%m-%Y %H:%M:%S")

    # Cetak struk sederhana
    print("\n--- STRUK PEMBAYARAN TOMORO ---")
    print(f"ID Pesanan : {id_pesanan}")
    print(f"Pelanggan  : {nama_pelanggan}")
    print(f"Menu       : {menu_dipilih} ({jumlah}x)")
    print(f"Total      : Rp{total_harga}")
    print(f"Bayar      : Rp{uang_bayar}")
    print(f"Kembalian  : Rp{kembalian}")
    print(f"tanggal    : {tanggal_struck}")
    print("Status     : Pesanan Selesai!")


# 2. FUNGSI READ (TAMPILKAN DATA PESANAN)
def read():
    print("\n=== DAFTAR PESANAN TOMORO COFFEE ===")
    if len(data_pesanan) == 0:
        print("Belum ada data pesanan.")
    else:
        for pesanan in data_pesanan:
            print(
                f"ID: {pesanan[0]} | Nama: {pesanan[1]} | Menu: {pesanan[2]} | "
                f"Jumlah: {pesanan[3]} | Total: Rp{pesanan[4]}"
            )


# 3. FUNGSI UPDATE (UBAH DATA PESANAN)
def update():
    print("\n=== UBAH DATA PESANAN ===")
    read()
    if len(data_pesanan) == 0:
        return

    id_cari = input("\nMasukkan ID Pesanan yang ingin diubah (contoh: TMR001): ").strip().upper()
    ditemukan = False

    for i in range(len(data_pesanan)):
        if data_pesanan[i][0] == id_cari:
            ditemukan = True
            # Ambil harga satuan saat ini sebelum diubah
            harga_satuan = data_pesanan[i][4] // data_pesanan[i][3]
            jumlah_saat_ini = data_pesanan[i][3]

            print(f"\nData saat ini: {data_pesanan[i][2]} ({jumlah_saat_ini}x) - Rp{data_pesanan[i][4]}")
            print("Apa yang ingin diubah?")
            print("1. Ubah Menu Minuman")
            print("2. Ubah Jumlah Pesanan")
            print("3. Ubah Menu & Jumlah")

            while True:
                opsi = input("Pilih opsi (1-3): ").strip()
                if opsi in ["1", "2", "3"]:
                    break
                print("Pilihan salah! Masukkan 1, 2, atau 3.")

            if opsi in ["1", "3"]:
                print("\nDaftar Menu Tomoro Coffee:")
                for idx in range(len(daftar_menu)):
                    print(f"{idx + 1}. {daftar_menu[idx][0]} - Rp{daftar_menu[idx][1]}")

                while True:
                    try:
                        pilih = int(input(f"Pilih nomor menu baru (1-{len(daftar_menu)}): "))
                        if 1 <= pilih <= len(daftar_menu):
                            break
                        else:
                            print(f"Nomor menu tidak tersedia, pilih 1 sampai {len(daftar_menu)}.")
                    except ValueError:
                        print("Input salah! Harap masukkan angka.")

                data_pesanan[i][2] = daftar_menu[pilih - 1][0]
                harga_satuan = daftar_menu[pilih - 1][1]

            if opsi in ["2", "3"]:
                while True:
                    try:
                        jumlah_baru = int(input("Masukkan jumlah pesanan baru: "))
                        if jumlah_baru > 0:
                            break
                        else:
                            print("Jumlah harus lebih dari 0.")
                    except ValueError:
                        print("Input salah! Masukkan bilangan bulat.")

                data_pesanan[i][3] = jumlah_baru

            # Hitung ulang total harga (indeks ke-4) berdasarkan menu & jumlah terbaru
            data_pesanan[i][4] = harga_satuan * data_pesanan[i][3]
            print(f"Data pesanan {id_cari} berhasil diperbarui!")
            break

    if not ditemukan:
        print("ID Pesanan tidak ditemukan.")


# 4. FUNGSI DELETE (HAPUS DATA PESANAN)
def delete():
    print("\n=== HAPUS DATA PESANAN ===")
    read()
    if len(data_pesanan) == 0:
        return

    id_hapus = input("\nMasukkan ID Pesanan yang ingin dihapus (contoh: TMR001): ").strip().upper()
    ditemukan = False

    for i in range(len(data_pesanan)):
        if data_pesanan[i][0] == id_hapus:
            data_pesanan.pop(i)
            ditemukan = True
            print(f"Pesanan {id_hapus} berhasil dihapus!")
            break

    if not ditemukan:
        print("ID Pesanan tidak ditemukan.")


# 5. SORTING
def sorting():
    print("\n=== URUTKAN PESANAN (TOTAL TERKECIL KE TERBESAR) ===")
    if len(data_pesanan) == 0:
        print("Belum ada data pesanan.")
        return

    # Salin data ke list sementara agar urutan asli tidak berubah
    hasil_urut = []
    for item in data_pesanan:
        hasil_urut.append(item)

    # Algoritma Bubble Sort berdasarkan indeks ke-4 (Total Harga)
    n = len(hasil_urut)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if hasil_urut[j][4] > hasil_urut[j + 1][4]:
                temp = hasil_urut[j]
                hasil_urut[j] = hasil_urut[j + 1]
                hasil_urut[j + 1] = temp

    for pesanan in hasil_urut:
        print(
            f"ID: {pesanan[0]} | Nama: {pesanan[1]} | Menu: {pesanan[2]} | "
            f"Jumlah: {pesanan[3]} | Total: Rp{pesanan[4]}"
        )


# 6. SEARCHING
def searching():
    print("\n=== CARI DATA PESANAN ===")
    if len(data_pesanan) == 0:
        print("Belum ada data pesanan.")
        return

    id_cari = input("Masukkan ID Pesanan yang dicari (contoh: TMR001): ").strip().upper()
    ditemukan = False

    # Algoritma Linear Search mengecek satu per satu dari awal list
    for pesanan in data_pesanan:
        if pesanan[0] == id_cari:
            print("\nData Ditemukan:")
            print(
                f"ID: {pesanan[0]} | Nama: {pesanan[1]} | Menu: {pesanan[2]} | "
                f"Jumlah: {pesanan[3]} | Total: Rp{pesanan[4]}"
            )
            ditemukan = True
            break

    if not ditemukan:
        print(f"Pesanan dengan ID {id_cari} tidak ditemukan.")


# Program utama (tampilan menu)
while True:
    print("\n==================================")
    print("   SISTEM KASIR TOMORO COFFEE")
    print("==================================")
    print("1. Tambah Pesanan")
    print("2. Tampilkan Pesanan")
    print("3. Ubah Jumlah Pesanan")
    print("4. Hapus Pesanan")
    print("5. Urutkan Total Biaya")
    print("6. Cari ID Pesanan")
    print("0. Keluar")

    pilihan = input("Pilih menu (0-6): ")

    if pilihan == "1":
        create()
    elif pilihan == "2":
        read()
    elif pilihan == "3":
        update()
    elif pilihan == "4":
        delete()
    elif pilihan == "5":
        sorting()
    elif pilihan == "6":
        searching()
    elif pilihan == "0":
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Menu salah! Silakan pilih angka 0 sampai 6.")
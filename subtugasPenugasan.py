anggota = [
    "Pemilik",
    "Anggota 1",
    "Anggota 2",
    "Anggota 3"
]


# Menampilkan seluruh subtugas
def tampilkan_subtugas(data):
    print("\n=== DAFTAR SUBTUGAS ===")

    if len(data["subtugas"]) == 0:
        print("Belum ada subtugas.")
        return

    for tugas in data["subtugas"]:
        print("----------------------------")
        print("ID             :", tugas["id"])
        print("Nama           :", tugas["nama"])
        print("Deskripsi      :", tugas["deskripsi"])
        print("Tenggat        :", tugas["tenggat"])
        print("Penanggung Jawab:", tugas["anggota"])
        print("Status         :", tugas["status"])


# Mencari subtugas berdasarkan ID
def cari_subtugas(data):
    tampilkan_subtugas(data)

    try:
        id_cari = int(input("\nMasukkan ID subtugas: "))
    except ValueError:
        print("ID harus berupa angka!")
        return None

    for tugas in data["subtugas"]:
        if tugas["id"] == id_cari:
            return tugas

    print("Subtugas tidak ditemukan!")
    return None


# Menambahkan subtugas
def tambah_subtugas(data):
    print("\n=== TAMBAH SUBTUGAS ===")

    nama = input("Nama subtugas: ").strip()

    if nama == "":
        print("Nama subtugas tidak boleh kosong!")
        return

    deskripsi = input("Deskripsi: ")
    tenggat = input("Tenggat waktu: ")

    id_baru = 1

    if len(data["subtugas"]) > 0:
        id_baru = max(tugas["id"] for tugas in data["subtugas"]) + 1

    data["subtugas"].append({
        "id": id_baru,
        "nama": nama,
        "deskripsi": deskripsi,
        "tenggat": tenggat,
        "anggota": None,
        "status": None
    })

    print("Subtugas berhasil ditambahkan!")


# Mengedit subtugas
def edit_subtugas(data):
    tugas = cari_subtugas(data)

    if tugas is None:
        return

    nama = input("Nama baru: ").strip()

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    tugas["nama"] = nama
    tugas["deskripsi"] = input("Deskripsi baru: ")
    tugas["tenggat"] = input("Tenggat baru: ")

    print("Subtugas berhasil diedit!")


# Menghapus subtugas
def hapus_subtugas(data):
    tugas = cari_subtugas(data)

    if tugas is None:
        return

    konfirmasi = input("Yakin menghapus subtugas? (y/n): ").lower()

    if konfirmasi == "y":
        data["subtugas"].remove(tugas)
        print("Subtugas berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan!")


# Memberikan subtugas kepada anggota
def penugasan_subtugas(data):
    tugas = cari_subtugas(data)

    if tugas is None:
        return

    print("\n=== DAFTAR ANGGOTA ===")

    for i, nama in enumerate(anggota):
        print(i + 1, ".", nama)

    try:
        pilihan = int(input("Pilih anggota: "))
    except ValueError:
        print("Pilihan harus berupa angka!")
        return

    if pilihan < 1 or pilihan > len(anggota):
        print("Anggota tidak ditemukan!")
        return

    tugas["anggota"] = anggota[pilihan - 1]
    tugas["status"] = None  # diisi nanti oleh anggota

    print("Subtugas berhasil diberikan kepada", tugas["anggota"])


# Menu utama program
def main():
    data = {"subtugas": []}

    while True:
        print("\n================================")
        print("   SUBTUGAS DAN PENUGASAN")
        print("================================")
        print("1. Tambah subtugas")
        print("2. Lihat subtugas")
        print("3. Edit subtugas")
        print("4. Hapus subtugas")
        print("5. Penugasan anggota")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_subtugas(data)
        elif pilihan == "2":
            tampilkan_subtugas(data)
        elif pilihan == "3":
            edit_subtugas(data)
        elif pilihan == "4":
            hapus_subtugas(data)
        elif pilihan == "5":
            penugasan_subtugas(data)
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia!")


main()

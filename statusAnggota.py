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
        print("Status         :", nama_status(data, tugas["status"]))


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

    # Status dikosongkan hanya jika penanggung jawab berganti
    if tugas["anggota"] != anggota[pilihan - 1]:
        tugas["anggota"] = anggota[pilihan - 1]
        tugas["status"] = None

    print("Subtugas berhasil diberikan kepada", tugas["anggota"])


# STATUS PER ANGGOA

# Setiap pengguna otomatis punya tiga label awal
def buat_label_awal():
    label = []
    id_label = 1

    for pemilik in anggota:
        for nama in ["Belum Dikerjakan", "Dikerjakan", "Selesai"]:
            label.append({"id": id_label, "pemilik": pemilik, "nama": nama})
            id_label += 1

    return label


# Mengubah id label menjadi nama label
def nama_status(data, id_label):
    for label in data["label"]:
        if label["id"] == id_label:
            return label["nama"]

    return "-"


def tampilkan_label(data, pengguna):
    print("\n=== LABEL STATUS SAYA ===")
    ada = False

    for label in data["label"]:
        if label["pemilik"] == pengguna:
            print(label["id"], ".", label["nama"])
            ada = True

    if not ada:
        print("Belum ada label.")


# Hanya label milik sendiri yang bisa dipilih
def cari_label(data, pengguna):
    tampilkan_label(data, pengguna)

    try:
        id_cari = int(input("Masukkan ID label: "))
    except ValueError:
        print("ID harus berupa angka!")
        return None

    for label in data["label"]:
        if label["id"] == id_cari and label["pemilik"] == pengguna:
            return label

    print("Label tidak ditemukan!")
    return None


def tambah_label(data, pengguna):
    nama = input("Nama label baru: ").strip()

    if nama == "":
        print("Nama label tidak boleh kosong!")
        return

    id_baru = 1

    if len(data["label"]) > 0:
        id_baru = max(label["id"] for label in data["label"]) + 1

    data["label"].append({"id": id_baru, "pemilik": pengguna, "nama": nama})
    print("Label berhasil ditambahkan!")


def edit_label(data, pengguna):
    label = cari_label(data, pengguna)

    if label is None:
        return

    nama = input("Nama label baru: ").strip()

    if nama == "":
        print("Nama label tidak boleh kosong!")
        return

    label["nama"] = nama
    print("Label berhasil diedit!")


def hapus_label(data, pengguna):
    label = cari_label(data, pengguna)

    if label is None:
        return

    # Label yang masih dipakai tidak boleh dihapus
    for tugas in data["subtugas"]:
        if tugas["status"] == label["id"]:
            print("Label masih dipakai subtugas, tidak bisa dihapus!")
            return

    if input("Yakin menghapus label? (y/n): ").lower() == "y":
        data["label"].remove(label)
        print("Label berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan!")


# Anggota hanya boleh mengubah status subtugas miliknya
def perbarui_status(data, pengguna):
    tugas = cari_subtugas(data)

    if tugas is None:
        return

    if tugas["anggota"] != pengguna:
        print("Ditolak! Subtugas ini bukan tanggung jawab Anda.")
        return

    label = cari_label(data, pengguna)

    if label is None:
        return

    tugas["status"] = label["id"]
    print("Status berhasil diperbarui!")


def pilih_pengguna():
    while True:
        print("\n=== LOGIN (SIMULASI) ===")

        for i, nama in enumerate(anggota):
            print(i + 1, ".", nama)

        pilihan = input("Pilih pengguna: ")

        for i, nama in enumerate(anggota):
            if pilihan == str(i + 1):
                return nama

        print("Pengguna tidak ditemukan!")


def main():
    data = {"subtugas": [], "label": buat_label_awal()}
    pengguna = pilih_pengguna()

    while True:
        print("\n================================")
        print("   SUBTUGAS DAN STATUS")
        print("   Login:", pengguna)
        print("================================")
        if pengguna == "Pemilik":
            print("1. Tambah subtugas")
        print("2. Lihat subtugas dan status")
        if pengguna == "Pemilik":
            print("3. Edit subtugas")
            print("4. Hapus subtugas")
            print("5. Penugasan anggota")
        print("6. Perbarui status subtugas")
        print("7. Lihat label status")
        print("8. Tambah label status")
        print("9. Edit label status")
        print("10. Hapus label status")
        print("11. Ganti pengguna")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan in ["1", "3", "4", "5"] and pengguna != "Pemilik":
            print("Hanya Pemilik yang boleh memakai menu ini!")
        elif pilihan == "1":
            tambah_subtugas(data)
        elif pilihan == "2":
            tampilkan_subtugas(data)
        elif pilihan == "3":
            edit_subtugas(data)
        elif pilihan == "4":
            hapus_subtugas(data)
        elif pilihan == "5":
            penugasan_subtugas(data)
        elif pilihan == "6":
            perbarui_status(data, pengguna)
        elif pilihan == "7":
            tampilkan_label(data, pengguna)
        elif pilihan == "8":
            tambah_label(data, pengguna)
        elif pilihan == "9":
            edit_label(data, pengguna)
        elif pilihan == "10":
            hapus_label(data, pengguna)
        elif pilihan == "11":
            pengguna = pilih_pengguna()
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia!")


main()

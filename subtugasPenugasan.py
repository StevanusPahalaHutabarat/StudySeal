anggota = ["Pemilik", "Anggota 1", "Anggota 2", "Anggota 3"]
subtugas = []

label = {}
for nama in anggota:
    label[nama] = ["Belum Dikerjakan", "Dikerjakan", "Selesai"]

def pilih(daftar):
    for i in range(len(daftar)):
        print(i + 1, ".", daftar[i])

    nomor = input("Pilih nomor: ")

    for i in range(len(daftar)):
        if nomor == str(i + 1):
            return i

    print("Pilihan tidak tersedia!")
    return -1


def pilih_subtugas():
    if len(subtugas) == 0:
        print("Belum ada subtugas.")
        return -1

    daftar_nama = []
    for s in subtugas:
        daftar_nama.append(s["nama"])

    return pilih(daftar_nama)


def lihat_subtugas():
    if len(subtugas) == 0:
        print("Belum ada subtugas.")

    for s in subtugas:
        print("------------------------")
        print("Nama             :", s["nama"])
        print("Deskripsi        :", s["deskripsi"])
        print("Tenggat          :", s["tenggat"])
        print("Penanggung jawab :", s["anggota"])
        print("Status           :", s["status"])


def tambah_subtugas():
    nama = input("Nama subtugas: ")

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    deskripsi = input("Deskripsi: ")
    tenggat = input("Tenggat: ")

    subtugas.append({
        "nama": nama,
        "deskripsi": deskripsi,
        "tenggat": tenggat,
        "anggota": "-",
        "status": "-"
    })
    print("Subtugas ditambahkan!")


def edit_subtugas():
    i = pilih_subtugas()

    if i == -1:
        return

    nama = input("Nama baru: ")

    if nama == "":
        print("Nama tidak boleh kosong!")
        return

    subtugas[i]["nama"] = nama
    subtugas[i]["deskripsi"] = input("Deskripsi baru: ")
    subtugas[i]["tenggat"] = input("Tenggat baru: ")
    print("Subtugas diedit!")


def hapus_subtugas():
    i = pilih_subtugas()

    if i == -1:
        return

    if input("Yakin hapus? (y/n): ") == "y":
        subtugas.pop(i)
        print("Subtugas dihapus!")


def tugaskan_subtugas():
    i = pilih_subtugas()

    if i == -1:
        return

    a = pilih(anggota)

    if a == -1:
        return

    if subtugas[i]["anggota"] != anggota[a]:
        subtugas[i]["anggota"] = anggota[a]
        subtugas[i]["status"] = "-"

    print("Subtugas ditugaskan!")


def perbarui_status(pengguna):
    i = pilih_subtugas()

    if i == -1:
        return

    if subtugas[i]["anggota"] != pengguna:
        print("Ini bukan subtugas Anda!")
        return

    n = pilih(label[pengguna])

    if n != -1:
        subtugas[i]["status"] = label[pengguna][n]
        print("Status diperbarui!")


def lihat_label(pengguna):
    for nama in label[pengguna]:
        print("-", nama)


def tambah_label(pengguna):
    nama = input("Nama label: ")

    if nama == "" or nama in label[pengguna]:
        print("Nama label kosong atau sudah ada!")
        return

    label[pengguna].append(nama)
    print("Label ditambahkan!")


def edit_label(pengguna):
    n = pilih(label[pengguna])

    if n == -1:
        return

    lama = label[pengguna][n]
    baru = input("Nama baru: ")

    if baru == "" or baru in label[pengguna]:
        print("Nama label kosong atau sudah ada!")
        return

    label[pengguna][n] = baru

    for s in subtugas:
        if s["anggota"] == pengguna and s["status"] == lama:
            s["status"] = baru

    print("Label diedit!")


def hapus_label(pengguna):
    n = pilih(label[pengguna])

    if n == -1:
        return

    for s in subtugas:
        if s["anggota"] == pengguna and s["status"] == label[pengguna][n]:
            print("Label masih dipakai!")
            return

    if input("Yakin hapus? (y/n): ") == "y":
        label[pengguna].pop(n)
        print("Label dihapus!")


def login():
    a = -1

    while a == -1:
        print("\n=== LOGIN ===")
        a = pilih(anggota)

    return anggota[a]


pengguna = login()
menu = ""

while menu != "0":
    print("\n=== STUDYSEAL ===  Login:", pengguna)
    print("1. Tambah subtugas    6. Perbarui status")
    print("2. Lihat subtugas     7. Lihat label")
    print("3. Edit subtugas      8. Tambah label")
    print("4. Hapus subtugas     9. Edit label")
    print("5. Tugaskan subtugas 10. Hapus label")
    print("11. Ganti pengguna    0. Keluar")
    menu = input("Pilih menu: ")

    if menu in ["1", "3", "4", "5"] and pengguna != "Pemilik":
        print("Hanya Pemilik yang boleh!")
    elif menu == "1":
        tambah_subtugas()
    elif menu == "2":
        lihat_subtugas()
    elif menu == "3":
        edit_subtugas()
    elif menu == "4":
        hapus_subtugas()
    elif menu == "5":
        tugaskan_subtugas()
    elif menu == "6":
        perbarui_status(pengguna)
    elif menu == "7":
        lihat_label(pengguna)
    elif menu == "8":
        tambah_label(pengguna)
    elif menu == "9":
        edit_label(pengguna)
    elif menu == "10":
        hapus_label(pengguna)
    elif menu == "11":
        pengguna = login()
    elif menu != "0":
        print("Menu tidak tersedia!")

print("Program selesai.")

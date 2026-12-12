import utils


def ambil_data(nama, kolom):
    return utils.baca_data(utils.file_data(nama), kolom)


def simpan_subtugas(data):
    utils.simpan_data(
        utils.file_data("subtugas"),
        utils.KOLOM_SUBTUGAS,
        data
    )


def simpan_label(data):
    utils.simpan_data(
        utils.file_data("label"),
        utils.KOLOM_LABEL,
        data
    )


def nama_pengguna(daftar_pengguna, id_pengguna):
    pengguna = utils.cari_record(
        daftar_pengguna, "id_pengguna", id_pengguna
    )
    if pengguna:
        return pengguna["nama"]
    return "Pengguna ID " + str(id_pengguna)


def nama_status(daftar_label, id_label):
    if id_label == "":
        return "Belum ditentukan"

    label = utils.cari_record(
        daftar_label, "id_label_status", id_label
    )
    if label:
        return label["nama_label_status"]
    return "Label tidak ditemukan"


def siapkan_label_awal(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = [
        x for x in label if x["id_pemilik"] == id_pengguna
    ]

    if milik_pengguna:
        return label

    nama_awal = ["Belum Dikerjakan", "Dikerjakan", "Selesai"]
    for nama in nama_awal:
        record = utils.buat_record(
            id_label_status=utils.id_berikutnya(label, "id_label_status"),
            id_pemilik=id_pengguna,
            nama_label_status=nama,
            warna=""
        )
        label.append(record)

    simpan_label(label)
    return label

def daftar_subtugas_anggota(id_pengguna):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)

    id_anggota_milik_pengguna = []
    for item in anggota:
        if item["id_pengguna"] == id_pengguna:
            id_anggota_milik_pengguna.append(item["id_anggota"])

    hasil = []
    for tugas in subtugas:
        if tugas["id_anggota"] in id_anggota_milik_pengguna:
            hasil.append(tugas)

    return hasil


def tampilkan_subtugas(id_pengguna):
    subtugas = daftar_subtugas_anggota(id_pengguna)
    label = ambil_data("label", utils.KOLOM_LABEL)

    print("\n=== SUBTUGAS SAYA ===")
    if not subtugas:
        print("Belum ada subtugas yang ditugaskan kepada Anda.")
        return

    for tugas in subtugas:
        print("------------------------------")
        print("ID Subtugas :", tugas["id_subtugas"])
        print("Nama        :", tugas["nama_subtugas"])
        print("Deskripsi   :", tugas["dekripsi"])
        print("Tenggat     :", tugas["tenggat_waktu"])
        print("Status      :", nama_status(label, tugas["id_label_status"]))


def pilih_subtugas_milik_pengguna(id_pengguna):
    subtugas = daftar_subtugas_anggota(id_pengguna)
    if not subtugas:
        print("Belum ada subtugas yang ditugaskan kepada Anda.")
        return None

    tampilkan_subtugas(id_pengguna)
    id_cari = input("Masukkan ID subtugas: ").strip()

    if not utils.semua_angka(id_cari):
        utils.tampilan_error("ID subtugas harus berupa angka.")
        return None

    tugas = utils.cari_record(
        subtugas, "id_subtugas", int(id_cari)
    )
    if not tugas:
        utils.tampilan_error("Subtugas tidak ditemukan atau bukan milik Anda.")
        return None

    return tugas

def tampilkan_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = [
        x for x in label if x["id_pemilik"] == id_pengguna
    ]

    print("\n=== LABEL STATUS SAYA ===")
    if not milik_pengguna:
        print("Belum ada label.")
        return

    for item in milik_pengguna:
        print(
            item["id_label_status"], ".",
            item["nama_label_status"],
            "| Warna:", item["warna"] or "-"
        )


def cari_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = [
        x for x in label if x["id_pemilik"] == id_pengguna
    ]

    if not milik_pengguna:
        print("Belum ada label status.")
        return None

    tampilkan_label(id_pengguna)
    id_cari = input("Masukkan ID label: ").strip()

    if not utils.semua_angka(id_cari):
        utils.tampilan_error("ID label harus berupa angka.")
        return None

    hasil = utils.cari_record(
        milik_pengguna, "id_label_status", int(id_cari)
    )
    if not hasil:
        utils.tampilan_error("Label tidak ditemukan.")
        return None

    return hasil


def tambah_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    nama = utils.input_wajib("Nama label baru: ")

    for item in label:
            if item["id_pemilik"] == id_pengguna and item["nama_label_status"].lower() == nama.lower():
                utils.tampilan_error("Nama label sudah digunakan.")
                return
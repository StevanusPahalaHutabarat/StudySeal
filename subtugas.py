import utils


def ambil_data(nama, kolom):
    return utils.baca_data(utils.file_data(nama), kolom)


def simpan_subtugas(data):
    utils.simpan_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS, data)


def daftar_anggota_tugas(id_tugas):
    anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)
    hasil = []

    for item in anggota:
        if item["id_tugas"] == id_tugas and item["status_undangan"] == "diterima":
            hasil.append(item)

    return hasil


def daftar_label():
    return ambil_data("label", utils.KOLOM_LABEL)


def nama_anggota(daftar_pengguna, id_pengguna):
    pengguna = utils.cari_record(daftar_pengguna, "id_pengguna", id_pengguna)
    if len(pengguna) > 0:
        return pengguna["nama"]
    return "Pengguna ID " + str(id_pengguna)


def nama_label(daftar_label, id_label):
    if id_label == "":
        return "-"

    label = utils.cari_record(daftar_label, "id_label_status", id_label)
    if len(label) > 0:
        return label["nama_label_status"]
    return "-"


def pilih_record(data, kunci_id, judul):
    if len(data) == 0:
        print("Belum ada", judul + ".")
        return {}

    for item in data:
        if "nama_subtugas" in item:
            label_tampil = item["nama_subtugas"]
        elif "nama" in item:
            label_tampil = item["nama"]
        else:
            label_tampil = "-"
        print(str(item[kunci_id]) + " - " + label_tampil)

    id_pilihan = utils.input_wajib("Masukkan ID: ")
    if not utils.semua_angka(id_pilihan):
        utils.tampilan_error("ID harus berupa angka.")
        return {}

    hasil = utils.cari_record(data, kunci_id, int(id_pilihan))
    if len(hasil) == 0:
        utils.tampilan_error(utils.kapital_awal(judul) + " tidak ditemukan.")
        return {}

    return hasil


def tampilkan_subtugas(id_tugas):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)
    pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)
    label = daftar_label()

    hasil = []
    for item in subtugas:
        if item["id_tugas"] == id_tugas:
            hasil.append(item)

    print("\n=== DAFTAR SUBTUGAS ===")
    if len(hasil) == 0:
        print("Belum ada subtugas untuk tugas ini.")
        return

    for item in hasil:
        data_anggota = {}
        if item["id_anggota"] != "":
            data_anggota = utils.cari_record(anggota, "id_anggota", item["id_anggota"])

        nama_penanggung = "-"
        if len(data_anggota) > 0:
            nama_penanggung = nama_anggota(pengguna, data_anggota["id_pengguna"])

        print("------------------------------")
        print("ID Subtugas       :", item["id_subtugas"])
        print("Nama              :", item["nama_subtugas"])
        print("Deskripsi         :", item["dekripsi"])
        print("Tenggat           :", item["tenggat_waktu"])
        print("Penanggung jawab  :", nama_penanggung)
        print("Status            :", nama_label(label, item["id_label_status"]))


def tambah_subtugas(id_tugas):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    tugas = ambil_data("tugas", utils.KOLOM_TUGAS)

    if len(utils.cari_record(tugas, "id_tugas", id_tugas)) == 0:
        utils.tampilan_error("Tugas utama tidak ditemukan.")
        return

    print("\n=== TAMBAH SUBTUGAS ===")
    nama = utils.input_wajib("Nama subtugas               : ")
    deskripsi = utils.input_optional("Deskripsi (boleh kosong)    : ")
    tenggat = utils.input_wajib("Tenggat waktu (YYYY-MM-DD)  : ")

    if not utils.tanggal_valid(tenggat):
        utils.tampilan_error("Format tenggat harus YYYY-MM-DD.")
        return

    record = utils.buat_record(
        id_subtugas=utils.id_berikutnya(subtugas, "id_subtugas"),
        id_tugas=id_tugas,
        id_anggota="",
        id_label_status="",
        nama_subtugas=nama,
        dekripsi=deskripsi,
        tenggat_waktu=tenggat,
        waktu_pembaruan=utils.waktu_sekarang()
    )

    utils.tambah_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS, record)
    print("Subtugas berhasil ditambahkan dan disimpan.")


def edit_subtugas(id_tugas):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    pilihan = []
    for item in subtugas:
        if item["id_tugas"] == id_tugas:
            pilihan.append(item)

    target = pilih_record(pilihan, "id_subtugas", "subtugas")
    if len(target) == 0:
        return

    print("Kosongkan input jika tidak ingin mengubah nilai.")
    nama = utils.input_optional("Nama baru (kosong = tetap)       : ")
    deskripsi = utils.input_optional("Deskripsi baru (kosong = tetap)  : ")
    tenggat = utils.input_optional("Tenggat baru (YYYY-MM-DD)        : ")

    if nama != "":
        target["nama_subtugas"] = nama
    if deskripsi != "":
        target["dekripsi"] = deskripsi
    if tenggat != "":
        if not utils.tanggal_valid(tenggat):
            utils.tampilan_error("Format tenggat harus YYYY-MM-DD.")
            return
        target["tenggat_waktu"] = tenggat

    target["waktu_pembaruan"] = utils.waktu_sekarang()
    simpan_subtugas(subtugas)
    print("Subtugas berhasil diperbarui.")


def hapus_subtugas(id_tugas):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    pilihan = []
    for item in subtugas:
        if item["id_tugas"] == id_tugas:
            pilihan.append(item)

    target = pilih_record(pilihan, "id_subtugas", "subtugas")
    if len(target) == 0:
        return

    if utils.konfirmasi_hapus(target["nama_subtugas"]):
        sisa = []
        for item in subtugas:
            if item["id_subtugas"] != target["id_subtugas"]:
                sisa.append(item)
        simpan_subtugas(sisa)
        print("Subtugas berhasil dihapus.")


def penugasan_subtugas(id_tugas):
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    pilihan = []
    for item in subtugas:
        if item["id_tugas"] == id_tugas:
            pilihan.append(item)

    target = pilih_record(pilihan, "id_subtugas", "subtugas")
    if len(target) == 0:
        return

    anggota = daftar_anggota_tugas(id_tugas)
    pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)

    if len(anggota) == 0:
        print("Belum ada anggota yang menerima undangan pada tugas ini.")
        return

    print("\n=== DAFTAR ANGGOTA ===")
    for item in anggota:
        print(
            str(item["id_anggota"]) + ".",
            nama_anggota(pengguna, item["id_pengguna"]),
            "- Peran:",
            item["peran"]
        )

    id_pilihan = utils.input_wajib("Masukkan ID anggota: ")
    if not utils.semua_angka(id_pilihan):
        utils.tampilan_error("ID anggota harus berupa angka.")
        return

    anggota_pilihan = utils.cari_record(anggota, "id_anggota", int(id_pilihan))
    if len(anggota_pilihan) == 0:
        utils.tampilan_error("Anggota tidak ditemukan.")
        return

    target["id_anggota"] = anggota_pilihan["id_anggota"]
    target["id_label_status"] = ""
    target["waktu_pembaruan"] = utils.waktu_sekarang()

    simpan_subtugas(subtugas)
    print(
        "Subtugas berhasil diberikan kepada",
        nama_anggota(pengguna, anggota_pilihan["id_pengguna"])
    )


def main(id_pengguna=0):
    utils.siapkan_folder_data()

    if id_pengguna == 0:
        id_pengguna_text = utils.input_wajib("Masukkan ID pengguna pemilik tugas: ")
        if not utils.semua_angka(id_pengguna_text):
            utils.tampilan_error("ID pengguna harus berupa angka.")
            return
        id_pengguna = int(id_pengguna_text)

    daftar_tugas = ambil_data("tugas", utils.KOLOM_TUGAS)
    tugas_saya = []
    for t in daftar_tugas:
        if t["id_pemilik"] == id_pengguna:
            tugas_saya.append(t)

    if len(tugas_saya) == 0:
        utils.tampilan_error("Belum ada tugas yang Anda miliki.")
        return

    print("\n=== DAFTAR TUGAS ANDA ===")
    utils.cetak_table(tugas_saya, ("id_tugas", "judul_tugas", "tenggat_waktu"))

    id_tugas_text = utils.input_wajib("Masukkan ID tugas: ")
    if not utils.semua_angka(id_tugas_text):
        utils.tampilan_error("ID tugas harus berupa angka.")
        return

    id_tugas = int(id_tugas_text)
    if not utils.apakah_pemilik_tugas(id_pengguna, id_tugas):
        utils.tampilan_error("Pengguna bukan pemilik tugas tersebut.")
        return

    while True:
        utils.cetak_menu(
            "SUBTUGAS DAN PENUGASAN",
            "Tambah subtugas",
            "Lihat subtugas",
            "Edit subtugas",
            "Hapus subtugas",
            "Tugaskan subtugas kepada anggota",
            "Kembali"
        )
        pilihan = utils.input_menu_angka(6)

        if pilihan == 1:
            tambah_subtugas(id_tugas)
        elif pilihan == 2:
            tampilkan_subtugas(id_tugas)
        elif pilihan == 3:
            edit_subtugas(id_tugas)
        elif pilihan == 4:
            hapus_subtugas(id_tugas)
        elif pilihan == 5:
            penugasan_subtugas(id_tugas)
        else:
            return

import utils


def ambil_data(nama, kolom):
    return utils.baca_data(utils.file_data(nama), kolom)


def simpan_subtugas(data):
    utils.simpan_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS, data)


def simpan_label(data):
    utils.simpan_data(utils.file_data("label"), utils.KOLOM_LABEL, data)


def nama_pengguna(daftar_pengguna, id_pengguna):
    pengguna = utils.cari_record(daftar_pengguna, "id_pengguna", id_pengguna)
    if len(pengguna) > 0:
        return pengguna["nama"]
    return "Pengguna ID " + str(id_pengguna)


def nama_status(daftar_label, id_label):
    if id_label == "":
        return "Belum ditentukan"

    label = utils.cari_record(daftar_label, "id_label_status", id_label)
    if len(label) > 0:
        return label["nama_label_status"]
    return "Label tidak ditemukan"


def siapkan_label_awal(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = []
    for item in label:
        if item["id_pemilik"] == id_pengguna:
            milik_pengguna.append(item)

    if len(milik_pengguna) > 0:
        return label

    nama_awal = ("Belum Dikerjakan", "Dikerjakan", "Selesai")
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
        if item["id_pengguna"] == id_pengguna and item["status_undangan"] == "diterima":
            id_anggota_milik_pengguna.append(item["id_anggota"])

    hasil = []
    for item in subtugas:
        if item["id_anggota"] in id_anggota_milik_pengguna:
            hasil.append(item)

    return hasil


def tampilkan_subtugas(id_pengguna):
    subtugas = daftar_subtugas_anggota(id_pengguna)
    label = ambil_data("label", utils.KOLOM_LABEL)

    print("\n=== SUBTUGAS SAYA ===")
    if len(subtugas) == 0:
        print("Belum ada subtugas yang ditugaskan kepada Anda.")
        return

    for item in subtugas:
        print("------------------------------")
        print("ID Subtugas :", item["id_subtugas"])
        print("Nama        :", item["nama_subtugas"])
        print("Deskripsi   :", item["dekripsi"])
        print("Tenggat     :", item["tenggat_waktu"])
        print("Status      :", nama_status(label, item["id_label_status"]))


def pilih_subtugas_milik_pengguna(id_pengguna):
    subtugas = daftar_subtugas_anggota(id_pengguna)
    if len(subtugas) == 0:
        print("Belum ada subtugas yang ditugaskan kepada Anda.")
        return {}

    tampilkan_subtugas(id_pengguna)
    id_cari = utils.input_wajib("Masukkan ID subtugas: ")

    if not utils.semua_angka(id_cari):
        utils.tampilan_error("ID subtugas harus berupa angka.")
        return {}

    hasil = utils.cari_record(subtugas, "id_subtugas", int(id_cari))
    if len(hasil) == 0:
        utils.tampilan_error("Subtugas tidak ditemukan atau bukan milik Anda.")
        return {}

    return hasil


def tampilkan_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = []
    for item in label:
        if item["id_pemilik"] == id_pengguna:
            milik_pengguna.append(item)

    print("\n=== LABEL STATUS SAYA ===")
    if len(milik_pengguna) == 0:
        print("Belum ada label.")
        return

    for item in milik_pengguna:
        warna = item["warna"]
        if warna == "":
            warna = "-"
        print(
            str(item["id_label_status"]) + ".",
            item["nama_label_status"],
            "| Warna:",
            warna
        )


def cari_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    milik_pengguna = []
    for item in label:
        if item["id_pemilik"] == id_pengguna:
            milik_pengguna.append(item)

    if len(milik_pengguna) == 0:
        print("Belum ada label status.")
        return {}

    tampilkan_label(id_pengguna)
    id_cari = utils.input_wajib("Masukkan ID label: ")

    if not utils.semua_angka(id_cari):
        utils.tampilan_error("ID label harus berupa angka.")
        return {}

    hasil = utils.cari_record(milik_pengguna, "id_label_status", int(id_cari))
    if len(hasil) == 0:
        utils.tampilan_error("Label tidak ditemukan.")
        return {}

    return hasil


def tambah_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    nama = utils.input_wajib("Nama label baru            : ")

    for item in label:
        if item["id_pemilik"] == id_pengguna and item["nama_label_status"].lower() == nama.lower():
            utils.tampilan_error("Nama label sudah digunakan.")
            return

    warna = utils.input_optional("Warna label (boleh kosong) : ")
    record = utils.buat_record(
        id_label_status=utils.id_berikutnya(label, "id_label_status"),
        id_pemilik=id_pengguna,
        nama_label_status=nama,
        warna=warna
    )

    utils.tambah_data(utils.file_data("label"), utils.KOLOM_LABEL, record)
    print("Label berhasil ditambahkan.")


def edit_label(id_pengguna):
    item = cari_label(id_pengguna)
    if len(item) == 0:
        return

    label = ambil_data("label", utils.KOLOM_LABEL)
    target = utils.cari_record(label, "id_label_status", item["id_label_status"])
    if len(target) == 0:
        utils.tampilan_error("Label tidak ditemukan.")
        return

    nama_baru = utils.input_wajib("Nama label baru                    : ")
    warna_baru = utils.input_optional("Warna baru (kosong = tidak diubah) : ")

    for lainnya in label:
        if (
            lainnya["id_pemilik"] == id_pengguna
            and lainnya["id_label_status"] != target["id_label_status"]
            and lainnya["nama_label_status"].lower() == nama_baru.lower()
        ):
            utils.tampilan_error("Nama label sudah digunakan.")
            return

    target["nama_label_status"] = nama_baru
    if warna_baru != "":
        target["warna"] = warna_baru

    simpan_label(label)
    print("Label berhasil diperbarui.")


def hapus_label(id_pengguna):
    item = cari_label(id_pengguna)
    if len(item) == 0:
        return

    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    for tugas in subtugas:
        if tugas["id_label_status"] == item["id_label_status"]:
            utils.tampilan_error("Label masih digunakan oleh subtugas.")
            return

    if utils.konfirmasi_hapus(item["nama_label_status"]):
        label = ambil_data("label", utils.KOLOM_LABEL)
        sisa = []
        for data in label:
            if data["id_label_status"] != item["id_label_status"]:
                sisa.append(data)
        simpan_label(sisa)
        print("Label berhasil dihapus.")


def perbarui_status(id_pengguna):
    tugas = pilih_subtugas_milik_pengguna(id_pengguna)
    if len(tugas) == 0:
        return

    label = ambil_data("label", utils.KOLOM_LABEL)
    label_saya = []
    for item in label:
        if item["id_pemilik"] == id_pengguna:
            label_saya.append(item)

    if len(label_saya) == 0:
        print("Anda belum memiliki label status.")
        return

    print("\n=== PILIH STATUS BARU ===")
    for item in label_saya:
        print(str(item["id_label_status"]) + ".", item["nama_label_status"])

    id_pilihan = utils.input_wajib("Masukkan ID label: ")
    if not utils.semua_angka(id_pilihan):
        utils.tampilan_error("ID label harus berupa angka.")
        return

    pilihan = utils.cari_record(label_saya, "id_label_status", int(id_pilihan))
    if len(pilihan) == 0:
        utils.tampilan_error("Label tidak ditemukan atau bukan milik Anda.")
        return

    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    record_subtugas = utils.cari_record(subtugas, "id_subtugas", tugas["id_subtugas"])
    if len(record_subtugas) == 0:
        utils.tampilan_error("Subtugas tidak ditemukan.")
        return

    record_subtugas["id_label_status"] = pilihan["id_label_status"]
    record_subtugas["waktu_pembaruan"] = utils.waktu_sekarang()
    simpan_subtugas(subtugas)

    print("Status subtugas berhasil diperbarui.")


def main(id_pengguna=0):
    utils.siapkan_folder_data()

    if id_pengguna == 0:
        id_pengguna_text = utils.input_wajib("Masukkan ID pengguna: ")
        if not utils.semua_angka(id_pengguna_text):
            utils.tampilan_error("ID pengguna harus berupa angka.")
            return
        id_pengguna = int(id_pengguna_text)

    pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)
    if len(utils.cari_record(pengguna, "id_pengguna", id_pengguna)) == 0:
        utils.tampilan_error("Pengguna tidak ditemukan.")
        return

    siapkan_label_awal(id_pengguna)

    while True:
        utils.cetak_menu(
            "STATUS ANGGOTA",
            "Lihat subtugas saya",
            "Perbarui status subtugas",
            "Lihat label status",
            "Tambah label status",
            "Edit label status",
            "Hapus label status",
            "Kembali"
        )
        pilihan = utils.input_menu_angka(7)

        if pilihan == 1:
            tampilkan_subtugas(id_pengguna)
        elif pilihan == 2:
            perbarui_status(id_pengguna)
        elif pilihan == 3:
            tampilkan_label(id_pengguna)
        elif pilihan == 4:
            tambah_label(id_pengguna)
        elif pilihan == 5:
            edit_label(id_pengguna)
        elif pilihan == 6:
            hapus_label(id_pengguna)
        else:
            return

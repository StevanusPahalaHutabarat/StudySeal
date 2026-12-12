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

    warna = utils.input_optional("Warna label (boleh kosong): ")
    record = utils.buat_record(
        id_label_status=utils.id_berikutnya(label, "id_label_status"),
        id_pemilik=id_pengguna,
        nama_label_status=nama,
        warna=warna
    )

    utils.tambah_data(
        utils.file_data("label"),
        utils.KOLOM_LABEL,
        record
    )
    print("Label berhasil ditambahkan.")


def edit_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    item = cari_label(id_pengguna)

    if item is None:
        return

    nama_baru = utils.input_wajib("Nama label baru: ")
    warna_baru = utils.input_optional("Warna baru (kosong = tidak diubah): ")

    for lainnya in label:
        if (
            lainnya["id_pemilik"] == id_pengguna
            and lainnya["id_label_status"] != item["id_label_status"]
            and lainnya["nama_label_status"].lower() == nama_baru.lower()
        ):
            utils.tampilan_error("Nama label sudah digunakan.")
            return

    item["nama_label_status"] = nama_baru
    if warna_baru:
        item["warna"] = warna_baru

    simpan_label(label)
    print("Label berhasil diperbarui.")


def hapus_label(id_pengguna):
    label = ambil_data("label", utils.KOLOM_LABEL)
    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    item = cari_label(id_pengguna)

    if item is None:
        return

    for tugas in subtugas:
        if tugas["id_label_status"] == item["id_label_status"]:
            utils.tampilan_error("Label masih digunakan oleh subtugas.")
            return

    if utils.konfirmasi_hapus(item["nama_label_status"]):
        label.remove(item)
        simpan_label(label)
        print("Label berhasil dihapus.")


def perbarui_status(id_pengguna):
    tugas = pilih_subtugas_milik_pengguna(id_pengguna)
    if tugas is None:
        return

    label = ambil_data("label", utils.KOLOM_LABEL)
    label_saya = [
        x for x in label if x["id_pemilik"] == id_pengguna
    ]

    if not label_saya:
        print("Anda belum memiliki label status.")
        return

    print("\n=== PILIH STATUS BARU ===")
    for item in label_saya:
        print(item["id_label_status"], ".", item["nama_label_status"])

    id_pilihan = input("Masukkan ID label: ").strip()
    if not utils.semua_angka(id_pilihan):
        utils.tampilan_error("ID label harus berupa angka.")
        return

    pilihan = utils.cari_record(
        label_saya, "id_label_status", int(id_pilihan)
    )
    if not pilihan:
        utils.tampilan_error("Label tidak ditemukan atau bukan milik Anda.")
        return

    subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
    record_subtugas = utils.cari_record(
        subtugas, "id_subtugas", tugas["id_subtugas"]
    )

    record_subtugas["id_label_status"] = pilihan["id_label_status"]
    record_subtugas["waktu_pembaruan"] = utils.waktu_sekarang()
    simpan_subtugas(subtugas)

    print("Status subtugas berhasil diperbarui.")


def main():
    utils.siapkan_folder_data()

    id_pengguna_text = input("Masukkan ID pengguna: ").strip()
    if not utils.semua_angka(id_pengguna_text):
        utils.tampilan_error("ID pengguna harus berupa angka.")
        return

    id_pengguna = int(id_pengguna_text)
    pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)

    if not utils.cari_record(pengguna, "id_pengguna", id_pengguna):
        utils.tampilan_error("Pengguna tidak ditemukan.")
        return

    siapkan_label_awal(id_pengguna)

    while True:
        print("\n=== STATUS ANGGOTA ===")
        print("1. Lihat subtugas saya")
        print("2. Perbarui status subtugas")
        print("3. Lihat label status")
        print("4. Tambah label status")
        print("5. Edit label status")
        print("6. Hapus label status")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_subtugas(id_pengguna)
        elif pilihan == "2":
            perbarui_status(id_pengguna)
        elif pilihan == "3":
            tampilkan_label(id_pengguna)
        elif pilihan == "4":
            tambah_label(id_pengguna)
        elif pilihan == "5":
            edit_label(id_pengguna)
        elif pilihan == "6":
            hapus_label(id_pengguna)
        elif pilihan == "0":
            break
        else:
            utils.tampilan_error("Menu tidak tersedia.")


if __name__ == "__main__":
    main()

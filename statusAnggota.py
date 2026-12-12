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
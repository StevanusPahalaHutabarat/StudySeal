import utils

def ambil_data(nama, kolom):
    return utils.baca_data(utils.file_data(nama), kolom)

def simpan_subtugas(data):
    utils.simpan_data(
        utils.file_data("subtugas"),
        utils.KOLOM_SUBTUGAS,
        data
    )

def daftar_anggota_tugas(id_tugas):
    anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)
    hasil = []

    for item in anggota: 
        if item["id_tugas"] == id_tugas:
            hasil.append(item)

    return hasil

def daftar_label():
    return ambil_data("label", utils.KOLOM_LABEL)

def nama_anggota(daftar_pengguna, id_pengguna):
    pengguna = utils.cari.record(
        daftar_pengguna, "id_pengguna", id_pengguna
    )
    if pengguna:
        return pengguna("nama")
    return "pengguna ID " + str(id_pengguna)

def nama_label(daftar_label, id_label):
    if id_label == "":
        return "-"

    label = utils.cari_record(
        daftar_label, "id_label_status", id_label
    )
    if label:
        return label["nama_label_status"]
    return "-"

def pilih_record(data, kunci_id, judul):
    if len(data) == 0:
        print("Belun ada", judul + ",")
        return None

    for item in data:
        print(
            item[kunci_id], "-",
            item.get("nama_subtugas", item.get("nama", "-"))
        )
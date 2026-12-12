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
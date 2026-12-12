import utils

LABEL_AWAL = (
    ("Belum Dikerjakan", "abu-abu"),
    ("Dikerjakan", "kuning"),
    ("Selesai", "hijau")
)

def baca_semua_label():
    return utils.baca_data(utils.file_data("label"), utils.KOLOM_LABEL)

def baca_semua_subtugas():
    return utils.baca_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS)

def apakah_label_dipakai(id_label):
    semua_subtugas = baca_semua_subtugas()
    for s in semua_subtugas:
        if s["id_label_status"] == id_label:
            return True
    return False

def buat_label_awal(id_pengguna):
    daftar = baca_semua_label()

    for item in LABEL_AWAL:
        id_baru = utils.id_berikutnya(daftar, "id_label_status")
        record = utils.buat_record(
            id_label_status=id_baru,
            id_pemilik=id_pengguna,
            nama_label_status=item[0],
            warna=item[1]
        )
        daftar.append(record)

    utils.simpan_data(utils.file_data("label"), utils.KOLOM_LABEL, daftar)

def tambah_label(id_pengguna, nama_label, warna=""):
    nama_bersih = nama_label.strip()
    if nama_bersih == "":
        utils.tampilan_error("Nama label wajib diisi.")
        return 0

    daftar = baca_semua_label()
    id_baru = utils.id_berikutnya(daftar, "id_label_status")

    record = utils.buat_record(
        id_label_status=id_baru,
        id_pemilik=id_pengguna,
        nama_label_status=nama_bersih,
        warna=warna.strip()
    )
    utils.tambah_data(utils.file_data("label"), utils.KOLOM_LABEL, record)
    return id_baru

def lihat_daftar_label(id_pengguna):
    hasil = []
    semua_label = baca_semua_label()

    for label in semua_label:
        if label["id_pemilik"] == id_pengguna:
            hasil.append(label)

    return hasil

def ubah_label(id_pengguna, id_label, nama_baru, warna_baru=""):
    nama_bersih = nama_baru.strip()
    if nama_bersih == "":
        utils.tampilan_error("Nama label wajib diisi.")
        return False

    daftar = baca_semua_label()
    label = utils.cari_record(daftar, "id_label_status", id_label)

    if len(label) == 0 or label["id_pemilik"] != id_pengguna:
        utils.tampilan_error("Label tidak ditemukan.")
        return False

    label["nama_label_status"] = nama_bersih
    label["warna"] = warna_baru.strip()

    utils.simpan_data(utils.file_data("label"), utils.KOLOM_LABEL, daftar)
    return True

def hapus_label(id_pengguna, id_label):
    daftar = baca_semua_label()
    label = utils.cari_record(daftar, "id_label_status", id_label)

    if len(label) == 0 or label["id_pemilik"] != id_pengguna:
        utils.tampilan_error("Label tidak ditemukan.")
        return False

    if apakah_label_dipakai(id_label):
        utils.tampilan_error("Label masih dipakai oleh subtugas, tidak bisa dihapus.")
        return False

    sisa = []
    for item in daftar:
        if item["id_label_status"] != id_label:
            sisa.append(item)

    utils.simpan_data(utils.file_data("label"), utils.KOLOM_LABEL, sisa)
    return True

def menu_label(id_pengguna):
    while True:
        print("\n--- Label Status Saya ---")
        daftar = lihat_daftar_label(id_pengguna)
        utils.cetak_table(daftar, ["nama_label_status", "warna"])

        utils.cetak_menu("MENU LABEL STATUS", "Tambah label", "Ubah label", "Hapus label", "Kembali")
        pilihan = utils.input_menu_angka(4)

        if pilihan == 1:
            nama = utils.input_optional("Nama label            : ")
            warna = utils.input_optional("Warna (boleh kosong)  : ")
            id_baru = tambah_label(id_pengguna, nama, warna)
            if id_baru > 0:
                print("Label berhasil ditambahkan.")

        elif pilihan == 2:
            if len(daftar) == 0:
                utils.tampilan_error("Belum ada label.")
            else:
                print("Pilih nomor label (0 = batal)")
                nomor = utils.input_menu_angka(len(daftar), True)
                if nomor > 0:
                    id_dipilih = daftar[nomor - 1]["id_label_status"]
                    nama = utils.input_optional("Nama baru   : ")
                    warna = utils.input_optional("Warna baru  : ")
                    if ubah_label(id_pengguna, id_dipilih, nama, warna):
                        print("Label berhasil diubah.")

        elif pilihan == 3:
            if len(daftar) == 0:
                utils.tampilan_error("Belum ada label.")
            else:
                print("Pilih nomor label (0 = batal)")
                nomor = utils.input_menu_angka(len(daftar), True)
                if nomor > 0:
                    label_dipilih = daftar[nomor - 1]
                    if utils.konfirmasi_hapus("label " + label_dipilih["nama_label_status"]):
                        if hapus_label(id_pengguna, label_dipilih["id_label_status"]):
                            print("Label berhasil dihapus.")

        else:
            return
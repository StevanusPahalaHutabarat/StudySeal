import utils

kolomTugas = utils.KOLOM_TUGAS


def siapkanData():
    alamat = utils.file_data("tugas")
    if not utils.file_ada(alamat):
        utils.simpan_data(alamat, kolomTugas, [])


def ambilSemuaTugas():
    siapkanData()
    return utils.baca_data(utils.file_data("tugas"), kolomTugas)


def simpanSemuaTugas(daftarTugas):
    utils.simpan_data(utils.file_data("tugas"), kolomTugas, daftarTugas)


def jamValid(jam):
    if len(jam) != 5 or jam[2] != ":":
        return False
    if not utils.semua_angka(jam[0:2]) or not utils.semua_angka(jam[3:5]):
        return False
    if int(jam[0:2]) > 23 or int(jam[3:5]) > 59:
        return False
    return True


def tanggalValid(tanggal):
    if not utils.tanggal_valid(tanggal):
        return False

    tahun = int(tanggal[0:4])
    bulan = int(tanggal[5:7])
    hari = int(tanggal[8:10])
    if tahun < 1:
        return False

    jumlahHari = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if tahun % 400 == 0 or (tahun % 4 == 0 and tahun % 100 != 0):
        jumlahHari[1] = 29
    return hari <= jumlahHari[bulan - 1]


def tenggatValid(tenggat):
    if len(tenggat) != 16 or tenggat[10] != " ":
        return False
    return tanggalValid(tenggat[0:10]) and jamValid(tenggat[11:16])


def jadwalMilikPemilik(idJadwal, idPemilik):
    alamat = utils.file_data("jadwal")
    if not utils.file_ada(alamat):
        return False

    kolomJadwal = ("id_jadwal", "id_pemilik", "nama_matkul", "hari", "jam_mulai", "jam_selesai", "ruangan")
    jadwalKuliah = utils.baca_data(alamat, kolomJadwal)
    jadwal = utils.cari_record(jadwalKuliah, "id_jadwal", idJadwal)
    if len(jadwal) == 0:
        return False
    return jadwal["id_pemilik"] == idPemilik


def aksesJadwal(idJadwal, idPemilik):
    if not jadwalMilikPemilik(idJadwal, idPemilik):
        utils.tampilan_error("Jadwal tidak ditemukan atau bukan milik pengguna ini.")
        return False
    return True


def tugasUntukJadwal(idJadwal, idPemilik):
    daftarTugas = ambilSemuaTugas()
    tugasJadwal = []
    for tugas in daftarTugas:
        if tugas["id_jadwal"] == idJadwal and tugas["id_pemilik"] == idPemilik:
            tugasJadwal.append(tugas)

    for i in range(len(tugasJadwal)):
        for j in range(i + 1, len(tugasJadwal)):
            if tugasJadwal[j]["tenggat_waktu"] < tugasJadwal[i]["tenggat_waktu"]:
                sementara = tugasJadwal[i]
                tugasJadwal[i] = tugasJadwal[j]
                tugasJadwal[j] = sementara
    return tugasJadwal


def lihatTugas(idJadwal, idPemilik):
    if not aksesJadwal(idJadwal, idPemilik):
        return False
    tugasJadwal = tugasUntukJadwal(idJadwal, idPemilik)
    print("\nDAFTAR TUGAS (tenggat terdekat lebih dulu)")
    utils.cetak_table(tugasJadwal, ("id_tugas", "judul_tugas", "dekripsi", "tenggat_waktu", "status_tugas"))
    return True


def tambahTugas(idJadwal, idPemilik):
    if not aksesJadwal(idJadwal, idPemilik):
        return False

    judulTugas = utils.input_wajib("Judul tugas : ")
    deskripsi = utils.input_optional("Deskripsi (boleh kosong) : ")
    tenggat = utils.input_wajib("Tenggat (YYYY-MM-DD HH:MM) : ")
    if not tenggatValid(tenggat):
        utils.tampilan_error("Tanggal atau jam tidak valid. Gunakan YYYY-MM-DD HH:MM.")
        return False

    daftarTugas = ambilSemuaTugas()
    idBaru = utils.id_berikutnya(daftarTugas, "id_tugas")
    tugasBaru = {"id_tugas": idBaru, "id_jadwal": idJadwal,
                 "id_pemilik": idPemilik, "judul_tugas": judulTugas,
                 "dekripsi": deskripsi, "tenggat_waktu": tenggat,
                 "status_tugas": "belum selesai"}
    daftarTugas.append(tugasBaru)
    simpanSemuaTugas(daftarTugas)
    print("Tugas berhasil ditambahkan.")
    return True


def pilihTugas(idJadwal, idPemilik, daftarTugas):
    idPilihan = utils.input_wajib("Masukkan ID tugas (bukan nomor baris) : ")
    if not utils.semua_angka(idPilihan):
        utils.tampilan_error("ID tugas harus berupa angka.")
        return {}

    tugas = utils.cari_record(daftarTugas, "id_tugas", int(idPilihan))
    if len(tugas) == 0:
        utils.tampilan_error("Tugas tidak ditemukan.")
        return {}
    if tugas["id_jadwal"] != idJadwal or tugas["id_pemilik"] != idPemilik:
        utils.tampilan_error("Tugas bukan milik pengguna atau jadwal ini.")
        return {}
    return tugas


def editTugas(idJadwal, idPemilik):
    if not lihatTugas(idJadwal, idPemilik):
        return False
    daftarTugas = ambilSemuaTugas()
    tugas = pilihTugas(idJadwal, idPemilik, daftarTugas)
    if len(tugas) == 0:
        return False

    print("Masukkan data tugas yang baru.")
    judulTugas = utils.input_wajib("Judul tugas : ")
    deskripsi = utils.input_optional("Deskripsi (boleh kosong) : ")
    tenggat = utils.input_wajib("Tenggat (YYYY-MM-DD HH:MM) : ")
    if not tenggatValid(tenggat):
        utils.tampilan_error("Tanggal atau jam tidak valid. Data tidak disimpan.")
        return False

    tugas["judul_tugas"] = judulTugas
    tugas["dekripsi"] = deskripsi
    tugas["tenggat_waktu"] = tenggat
    simpanSemuaTugas(daftarTugas)
    print("Tugas berhasil diubah.")
    return True


def hapusTugas(idJadwal, idPemilik):
    if not lihatTugas(idJadwal, idPemilik):
        return False
    daftarTugas = ambilSemuaTugas()
    tugas = pilihTugas(idJadwal, idPemilik, daftarTugas)
    if len(tugas) == 0:
        return False
    if not utils.konfirmasi_hapus(tugas["judul_tugas"]):
        print("Penghapusan dibatalkan.")
        return False

    daftarBaru = []
    for data in daftarTugas:
        if data["id_tugas"] != tugas["id_tugas"]:
            daftarBaru.append(data)
    simpanSemuaTugas(daftarBaru)
    print("Tugas berhasil dihapus.")
    return True


def ubahStatusTugas(idJadwal, idPemilik):
    if not lihatTugas(idJadwal, idPemilik):
        return False
    daftarTugas = ambilSemuaTugas()
    tugas = pilihTugas(idJadwal, idPemilik, daftarTugas)
    if len(tugas) == 0:
        return False

    utils.cetak_menu("STATUS TUGAS", "Belum selesai", "Selesai")
    pilihan = utils.input_menu_angka(2)
    if pilihan == 1:
        tugas["status_tugas"] = "belum selesai"
    else:
        tugas["status_tugas"] = "selesai"
    simpanSemuaTugas(daftarTugas)
    print("Status tugas berhasil diubah.")
    return True


def hapusTugasDariJadwal(idJadwal):
    daftarTugas = ambilSemuaTugas()
    daftarBaru = []
    for tugas in daftarTugas:
        if tugas["id_jadwal"] != idJadwal:
            daftarBaru.append(tugas)
    simpanSemuaTugas(daftarBaru)


def menuTugas(idJadwal, idPemilik):
    if not aksesJadwal(idJadwal, idPemilik):
        return
    pilihan = 0
    while pilihan != 6:
        utils.cetak_menu("TUGAS JADWAL " + str(idJadwal), "Lihat tugas",
                         "Tambah tugas", "Edit tugas", "Hapus tugas",
                         "Ubah status tugas", "Kembali")
        pilihan = utils.input_menu_angka(6)
        if pilihan == 1:
            lihatTugas(idJadwal, idPemilik)
        elif pilihan == 2:
            tambahTugas(idJadwal, idPemilik)
        elif pilihan == 3:
            editTugas(idJadwal, idPemilik)
        elif pilihan == 4:
            hapusTugas(idJadwal, idPemilik)
        elif pilihan == 5:
            ubahStatusTugas(idJadwal, idPemilik)


menuTugas(1, 1)
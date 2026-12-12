import utils
import tugas

kolomJadwal = ("id_jadwal", "id_pemilik", "nama_matkul", "hari", "jam_mulai", "jam_selesai", "ruangan")
daftarHari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def siapkanData():
    alamat = utils.file_data("jadwal")
    if not utils.file_ada(alamat):
        utils.simpan_data(alamat, kolomJadwal, [])


def ambilSemuaJadwal():
    siapkanData()
    return utils.baca_data(utils.file_data("jadwal"), kolomJadwal)


def simpanSemuaJadwal(jadwalKuliah):
    utils.simpan_data(utils.file_data("jadwal"), kolomJadwal, jadwalKuliah)


def dataJadwalValid(hari, jamMulai, jamSelesai):
    if hari not in daftarHari:
        utils.tampilan_error("Hari harus Senin sampai Minggu.")
        return False
    if not tugas.jamValid(jamMulai) or not tugas.jamValid(jamSelesai):
        utils.tampilan_error("Jam tidak valid, gunakan format HH:MM.")
        return False
    if utils.jam_ke_menit(jamSelesai) <= utils.jam_ke_menit(jamMulai):
        utils.tampilan_error("Jam selesai harus lebih akhir dari jam mulai.")
        return False
    return True


def lihatJadwal(idPemilik):
    jadwalKuliah = ambilSemuaJadwal()
    jadwalPemilik = []
    for jadwal in jadwalKuliah:
        if jadwal["id_pemilik"] == idPemilik:
            jadwalPemilik.append(jadwal)
    print("\nDAFTAR JADWAL")
    utils.cetak_table(jadwalPemilik, ("id_jadwal", "nama_matkul", "hari", "jam_mulai", "jam_selesai", "ruangan"))


def tambahJadwal(idPemilik):
    namaMatkul = utils.input_wajib("Nama mata kuliah : ")
    hari = utils.kapital_awal(utils.input_wajib("Hari : "))
    jamMulai = utils.input_wajib("Jam mulai (HH:MM) : ")
    jamSelesai = utils.input_wajib("Jam selesai (HH:MM) : ")
    ruangan = utils.input_optional("Ruangan (boleh kosong) : ")
    if not dataJadwalValid(hari, jamMulai, jamSelesai):
        return False

    jadwalKuliah = ambilSemuaJadwal()
    idBaru = utils.id_berikutnya(jadwalKuliah, "id_jadwal")
    jadwalBaru = {"id_jadwal": idBaru, "id_pemilik": idPemilik,
                  "nama_matkul": namaMatkul, "hari": hari,
                  "jam_mulai": jamMulai, "jam_selesai": jamSelesai,
                  "ruangan": ruangan}
    jadwalKuliah.append(jadwalBaru)
    simpanSemuaJadwal(jadwalKuliah)
    print("Jadwal berhasil ditambahkan.")
    return True


def pilihJadwal(idPemilik, jadwalKuliah):
    idPilihan = utils.input_wajib("Masukkan ID jadwal (bukan nomor baris) : ")
    if not utils.semua_angka(idPilihan):
        utils.tampilan_error("ID jadwal harus berupa angka.")
        return {}

    jadwal = utils.cari_record(jadwalKuliah, "id_jadwal", int(idPilihan))
    if len(jadwal) == 0:
        utils.tampilan_error("Jadwal tidak ditemukan.")
        return {}
    if jadwal["id_pemilik"] != idPemilik:
        utils.tampilan_error("Jadwal bukan milik pengguna ini.")
        return {}
    return jadwal


def editJadwal(idPemilik):
    lihatJadwal(idPemilik)
    jadwalKuliah = ambilSemuaJadwal()
    jadwal = pilihJadwal(idPemilik, jadwalKuliah)
    if len(jadwal) == 0:
        return False

    print("Masukkan data jadwal yang baru.")
    namaMatkul = utils.input_wajib("Nama mata kuliah : ")
    hari = utils.kapital_awal(utils.input_wajib("Hari : "))
    jamMulai = utils.input_wajib("Jam mulai (HH:MM) : ")
    jamSelesai = utils.input_wajib("Jam selesai (HH:MM) : ")
    ruangan = utils.input_optional("Ruangan (boleh kosong) : ")
    if not dataJadwalValid(hari, jamMulai, jamSelesai):
        return False

    jadwal["nama_matkul"] = namaMatkul
    jadwal["hari"] = hari
    jadwal["jam_mulai"] = jamMulai
    jadwal["jam_selesai"] = jamSelesai
    jadwal["ruangan"] = ruangan
    simpanSemuaJadwal(jadwalKuliah)
    print("Jadwal berhasil diubah.")
    return True


def hapusJadwal(idPemilik):
    lihatJadwal(idPemilik)
    jadwalKuliah = ambilSemuaJadwal()
    jadwal = pilihJadwal(idPemilik, jadwalKuliah)
    if len(jadwal) == 0:
        return False
    print("Semua tugas di bawah jadwal ini juga akan dihapus.")
    if not utils.konfirmasi_hapus(jadwal["nama_matkul"]):
        print("Penghapusan dibatalkan.")
        return False

    jadwalBaru = []
    for data in jadwalKuliah:
        if data["id_jadwal"] != jadwal["id_jadwal"]:
            jadwalBaru.append(data)
    tugas.hapusTugasDariJadwal(jadwal["id_jadwal"])
    simpanSemuaJadwal(jadwalBaru)
    print("Jadwal dan tugas di bawahnya berhasil dihapus.")
    return True


def bukaTugas(idPemilik):
    lihatJadwal(idPemilik)
    jadwalKuliah = ambilSemuaJadwal()
    jadwal = pilihJadwal(idPemilik, jadwalKuliah)
    if len(jadwal) != 0:
        tugas.menuTugas(jadwal["id_jadwal"], idPemilik)


def menuJadwal(idPemilik):
    siapkanData()
    pilihan = 0
    while pilihan != 6:
        utils.cetak_menu("JADWAL STUDYSEAL", "Lihat jadwal", "Tambah jadwal", "Edit jadwal", "Hapus jadwal", "Tugas per jadwal", "Keluar")
        pilihan = utils.input_menu_angka(6)
        if pilihan == 1:
            lihatJadwal(idPemilik)
        elif pilihan == 2:
            tambahJadwal(idPemilik)
        elif pilihan == 3:
            editJadwal(idPemilik)
        elif pilihan == 4:
            hapusJadwal(idPemilik)
        elif pilihan == 5:
            bukaTugas(idPemilik)



menuJadwal(1)
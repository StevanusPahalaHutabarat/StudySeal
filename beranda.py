import utils

def baca_semua_tugas():
    return utils.baca_data(utils.file_data("tugas"), utils.KOLOM_TUGAS)

def baca_semua_anggota():
    return utils.baca_data(utils.file_data("anggota"), utils.KOLOM_ANGGOTA)

def baca_semua_subtugas():
    return utils.baca_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS)


def kumpulkan_id_tugas_terlihat(id_pengguna):
    daftar_id = []

    # 1. Ambil ID tugas milik sendiri
    semua_tugas = baca_semua_tugas()
    for t in semua_tugas:
        if t["id_pemilik"] == id_pengguna:
            if t["id_tugas"] not in daftar_id:
                daftar_id.append(t["id_tugas"])

    # 2. Ambil ID tugas kolaborasi yang undangannya sudah diterima
    semua_anggota = baca_semua_anggota()
    for a in semua_anggota:
        if a["id_pengguna"] == id_pengguna and a["status_undangan"] == "diterima":
            if a["id_tugas"] not in daftar_id:
                daftar_id.append(a["id_tugas"])

    return daftar_id

def urutkan_bubble(daftar_tugas, naik=True, kunci="tenggat_waktu"):
    # Salin isi list agar data aslinya tidak berubah
    hasil = []
    for item in daftar_tugas:
        hasil.append(item)

    jumlah = len(hasil)
    for i in range(jumlah - 1):
        for j in range(jumlah - 1 - i):
            sekarang = hasil[j][kunci]
            berikutnya = hasil[j + 1][kunci]

            if naik:
                harus_tukar = sekarang > berikutnya
            else:
                harus_tukar = sekarang < berikutnya

            if harus_tukar:
                sementara = hasil[j]
                hasil[j] = hasil[j + 1]
                hasil[j + 1] = sementara

    return hasil

def lihat_semua_tugas(id_pengguna, naik=True):
    id_terlihat = kumpulkan_id_tugas_terlihat(id_pengguna)
    hasil = []

    semua_tugas = baca_semua_tugas()
    for t in semua_tugas:
        if t["id_tugas"] in id_terlihat:
            hasil.append(t)

    return urutkan_bubble(hasil, naik)

def cari_tugas(id_pengguna, kata_kunci, naik=True):
    kunci = str(kata_kunci).strip().lower()
    if kunci == "":
        return []

    semua_tugas = lihat_semua_tugas(id_pengguna, naik)
    hasil = []

    for t in semua_tugas:
        cocok_id = utils.semua_angka(kunci) and t["id_tugas"] == int(kunci)
        cocok_nama = kunci in t["judul_tugas"].lower()

        if cocok_id or cocok_nama:
            hasil.append(t)

    return hasil

def apakah_tugas_kolaborasi(id_tugas):
    semua_anggota = baca_semua_anggota()
    for a in semua_anggota:
        if a["id_tugas"] == id_tugas and a["peran"] == "anggota" and a["status_undangan"] == "diterima":
            return True
    return False

def tampilkan_penanda(id_tugas):
    if apakah_tugas_kolaborasi(id_tugas):
        return "Kolaborasi"
    else:
        return "Individu"

def siapkan_tampilan(daftar_tugas):
    hasil = []
    for t in daftar_tugas:
        jenis = tampilkan_penanda(t["id_tugas"])

        record = utils.buat_record(
            id_tugas=t["id_tugas"],
            judul_tugas=t["judul_tugas"],
            tenggat_waktu=t["tenggat_waktu"],
            jenis=jenis,
            status_tugas=t["status_tugas"]
        )
        hasil.append(record)

    return hasil

def ringkasan_beranda(id_pengguna):
    hari_ini = utils.hitung_hari(utils.tanggal_hari_ini())
    daftar_sisa = []

    semua_tugas = lihat_semua_tugas(id_pengguna)
    for t in semua_tugas:
        if t["status_tugas"] != "selesai":
            tanggal = t["tenggat_waktu"][0:10]
            sisa = utils.hitung_hari(tanggal) - hari_ini
            daftar_sisa.append(sisa)

    print("--- Ringkasan ---")
    if len(daftar_sisa) == 0:
        print("Tidak ada tugas yang belum selesai.")
        return daftar_sisa

    total_hari = 0
    tersingkat = daftar_sisa[0]
    for hari in daftar_sisa:
        total_hari += hari
        if hari < tersingkat:
            tersingkat = hari

    rata_rata = round(total_hari / len(daftar_sisa), 1)

    print("Tugas belum selesai :", len(daftar_sisa))
    print("Sisa hari tersingkat:", tersingkat, "hari (negatif = sudah lewat)")
    print("Rata-rata sisa hari :", rata_rata, "hari")
    return daftar_sisa

def buka_detail_tugas(id_pengguna, id_tugas):
    daftar_boleh_dilihat = kumpulkan_id_tugas_terlihat(id_pengguna)
    if id_tugas not in daftar_boleh_dilihat:
        utils.tampilan_error("Kamu tidak punya akses ke tugas ini.")
        return

    t = utils.cari_record(baca_semua_tugas(), "id_tugas", id_tugas)

    if utils.apakah_pemilik_tugas(id_pengguna, id_tugas):
        peran_user = "Pemilik Tugas"
    else:
        peran_user = "Anggota Kolaborasi (Hanya Lihat)"

    print(f"\n=== DETAIL TUGAS ({peran_user}) ===")
    print("ID Tugas  :", t["id_tugas"])
    print("Judul     :", t["judul_tugas"])
    print("Deskripsi :", t["dekripsi"])
    print("Tenggat   :", t["tenggat_waktu"])
    print("Status    :", t["status_tugas"])

    # Tampilkan daftar anggota pada tugas ini
    daftar_anggota = []
    for a in baca_semua_anggota():
        if a["id_tugas"] == id_tugas:
            daftar_anggota.append(a)

    print("\n--- Anggota ---")
    utils.cetak_table(daftar_anggota, ["id_pengguna", "peran", "status_undangan"])

    # Tampilkan daftar subtugas pada tugas ini
    daftar_sub = []
    for s in baca_semua_subtugas():
        if s["id_tugas"] == id_tugas:
            daftar_sub.append(s)

    print("\n--- Daftar Subtugas ---")
    utils.cetak_table(daftar_sub, ["nama_subtugas", "tenggat_waktu", "id_label_status"])
    utils.jeda()

def menu_beranda(id_pengguna):
    naik = True
    while True:
        print("\n=== BERANDA ===")
        ringkasan_beranda(id_pengguna)
        print()

        daftar = lihat_semua_tugas(id_pengguna, naik)
        data_tabel = siapkan_tampilan(daftar)
        utils.cetak_table(data_tabel, ["id_tugas", "judul_tugas", "tenggat_waktu", "jenis", "status_tugas"])

        utils.cetak_menu("MENU BERANDA", "Buka detail tugas", "Cari tugas (ID / nama)", "Balik urutan (naik/turun)", "Kembali")
        pilihan = utils.input_menu_angka(4)

        if pilihan == 1:
            if len(daftar) == 0:
                utils.tampilan_error("Belum ada tugas.")
            else:
                print("Pilih nomor tugas (0 = batal)")
                nomor = utils.input_menu_angka(len(daftar), True)
                if nomor > 0:
                    id_dipilih = daftar[nomor - 1]["id_tugas"]
                    buka_detail_tugas(id_pengguna, id_dipilih)
        elif pilihan == 2:
            if len(daftar) == 0:
                utils.tampilan_error("Belum ada tugas.")
            else:
                kata_kunci = utils.input_optional("Masukkan ID atau nama tugas (kosong = batal) : ")
                if kata_kunci != "":
                    hasil = cari_tugas(id_pengguna, kata_kunci, naik)
                    print(f"\n--- Hasil Pencarian: {kata_kunci} ---")
                    if len(hasil) == 0:
                        utils.tampilan_error("Tugas tidak ditemukan.")
                        utils.jeda()
                    else:
                        data_hasil = siapkan_tampilan(hasil)
                        utils.cetak_table(data_hasil, ["id_tugas", "judul_tugas", "tenggat_waktu", "jenis", "status_tugas"])
                        print("Pilih nomor tugas untuk buka detail (0 = kembali)")
                        nomor = utils.input_menu_angka(len(hasil), True)
                        if nomor > 0:
                            id_dipilih = hasil[nomor - 1]["id_tugas"]
                            buka_detail_tugas(id_pengguna, id_dipilih)
        elif pilihan == 3:
            if naik:
                naik = False
            else:
                naik = True
        else:
            return

import utils


def baca_semua_pengguna():
    return utils.baca_data(utils.file_data("pengguna"), utils.KOLOM_PENGGUNA)


def baca_semua_tugas():
    return utils.baca_data(utils.file_data("tugas"), utils.KOLOM_TUGAS)


def baca_semua_anggota():
    return utils.baca_data(utils.file_data("anggota"), utils.KOLOM_ANGGOTA)


def simpan_semua_anggota(daftar):
    utils.simpan_data(utils.file_data("anggota"), utils.KOLOM_ANGGOTA, daftar)


def cari_pengguna_by_email(email):
    email_bersih = email.strip().lower()
    for p in baca_semua_pengguna():
        if p["email"].lower() == email_bersih:
            return p
    return {}


def sudah_jadi_anggota(id_tugas, email):
    pengguna = cari_pengguna_by_email(email)
    if len(pengguna) == 0:
        return False

    for a in baca_semua_anggota():
        if (a["id_tugas"] == id_tugas
                and a["id_pengguna"] == pengguna["id_pengguna"]
                and a["status_undangan"] == "diterima"):
            return True
    return False


def kirim_undangan(id_tugas, pengirim, email_tujuan):
    email_tujuan = email_tujuan.strip().lower()
    tugas = utils.cari_record(baca_semua_tugas(), "id_tugas", id_tugas)
    user_pengirim = cari_pengguna_by_email(pengirim)
    user_tujuan = cari_pengguna_by_email(email_tujuan)

    if not email_tujuan:
        return False, "Email tidak boleh kosong."
    if len(tugas) == 0:
        return False, "Tugas tidak ditemukan."
    if len(user_pengirim) == 0 or tugas["id_pemilik"] != user_pengirim["id_pengguna"]:
        return False, "Hanya pemilik tugas yang boleh mengundang."
    if len(user_tujuan) == 0:
        return False, "Email belum terdaftar."
    if email_tujuan == pengirim.strip().lower():
        return False, "Tidak bisa mengundang diri sendiri."
    if sudah_jadi_anggota(id_tugas, email_tujuan):
        return False, "Pengguna sudah menjadi anggota."

    daftar = baca_semua_anggota()
    for u in daftar:
        if (u["id_tugas"] == id_tugas
                and u["id_pengguna"] == user_tujuan["id_pengguna"]
                and u["status_undangan"] == "menunggu"):
            return False, "Undangan sebelumnya masih menunggu jawaban."

    utils.tambah_data(
        utils.file_data("anggota"),
        utils.KOLOM_ANGGOTA,
        utils.buat_record(
            id_anggota=utils.id_berikutnya(daftar, "id_anggota"),
            id_tugas=id_tugas,
            id_pengguna=user_tujuan["id_pengguna"],
            peran="anggota",
            status_undangan="menunggu",
            tanggal_undangan=utils.tanggal_hari_ini(),
            tanggal_bergabung=""
        )
    )
    return True, f"Undangan ke {email_tujuan} berhasil dikirim."


def jawab_undangan(id_undangan, email_login, terima=True):
    daftar = baca_semua_anggota()
    u = utils.cari_record(daftar, "id_anggota", id_undangan)
    user_login = cari_pengguna_by_email(email_login)

    if len(u) == 0:
        return False, "Undangan tidak ditemukan."
    if len(user_login) == 0 or u["id_pengguna"] != user_login["id_pengguna"]:
        return False, "Ini bukan undangan milik Anda."
    if u["status_undangan"] != "menunggu":
        return False, f"Undangan sudah {u['status_undangan']}."

    if terima:
        u["status_undangan"] = "diterima"
        u["tanggal_bergabung"] = utils.tanggal_hari_ini()
        simpan_semua_anggota(daftar)
        return True, "Undangan diterima."
    else:
        u["status_undangan"] = "ditolak"
        simpan_semua_anggota(daftar)
        return True, "Undangan ditolak."


def daftar_anggota(id_tugas, email_login):
    tugas = utils.cari_record(baca_semua_tugas(), "id_tugas", id_tugas)
    user_login = cari_pengguna_by_email(email_login)

    if len(tugas) == 0:
        return False, "Tugas tidak ditemukan."
    if len(user_login) == 0:
        return False, "Pengguna tidak ditemukan."

    adalah_pemilik = tugas["id_pemilik"] == user_login["id_pengguna"]
    if not adalah_pemilik and not sudah_jadi_anggota(id_tugas, email_login):
        return False, "Anda bukan anggota tugas ini."

    semua_pengguna = baca_semua_pengguna()
    hasil = []
    for a in baca_semua_anggota():
        if a["id_tugas"] == id_tugas:
            orang = utils.cari_record(semua_pengguna, "id_pengguna", a["id_pengguna"])
            if len(orang) > 0:
                email_orang = orang["email"]
                nama_orang = orang["nama"]
            else:
                email_orang = "-"
                nama_orang = "-"
            hasil.append(utils.buat_record(
                id_anggota=a["id_anggota"],
                id_tugas=a["id_tugas"],
                nama=nama_orang,
                email=email_orang,
                peran=a["peran"],
                status_undangan=a["status_undangan"]
            ))
    return True, hasil


def keluarkan_anggota(id_tugas, pelaksana, email_anggota, konfirmasi=False):
    tugas = utils.cari_record(baca_semua_tugas(), "id_tugas", id_tugas)
    user_pelaksana = cari_pengguna_by_email(pelaksana)
    user_target = cari_pengguna_by_email(email_anggota)

    if len(tugas) == 0:
        return False, "Tugas tidak ditemukan."
    if len(user_pelaksana) == 0 or tugas["id_pemilik"] != user_pelaksana["id_pengguna"]:
        return False, "Hanya pemilik tugas yang boleh mengeluarkan anggota."
    if len(user_target) == 0:
        return False, "Pengguna tidak ditemukan."
    if user_target["id_pengguna"] == tugas["id_pemilik"]:
        return False, "Pemilik tugas tidak bisa dikeluarkan."
    if not sudah_jadi_anggota(id_tugas, email_anggota):
        return False, "Pengguna bukan anggota tugas ini."
    if not konfirmasi:
        return False, f"Konfirmasi diperlukan untuk mengeluarkan {email_anggota}."

    daftar = baca_semua_anggota()
    sisa = []
    id_anggota_dihapus = -1
    for a in daftar:
        if a["id_tugas"] == id_tugas and a["id_pengguna"] == user_target["id_pengguna"]:
            id_anggota_dihapus = a["id_anggota"]
        else:
            sisa.append(a)
    simpan_semua_anggota(sisa)

    if id_anggota_dihapus != -1:
        daftar_sub = utils.baca_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS)
        for s in daftar_sub:
            if s["id_tugas"] == id_tugas and s["id_anggota"] == id_anggota_dihapus:
                s["id_anggota"] = ""
        utils.simpan_data(utils.file_data("subtugas"), utils.KOLOM_SUBTUGAS, daftar_sub)

    return True, f"{email_anggota} berhasil dikeluarkan."


def daftar_undangan_masuk(email_login):
    user_login = cari_pengguna_by_email(email_login)
    if len(user_login) == 0:
        return []

    semua_tugas = baca_semua_tugas()
    semua_pengguna = baca_semua_pengguna()
    hasil = []

    for u in baca_semua_anggota():
        if u["id_pengguna"] == user_login["id_pengguna"] and u["status_undangan"] == "menunggu":
            tugas = utils.cari_record(semua_tugas, "id_tugas", u["id_tugas"])
            nama_pengirim = "-"
            if len(tugas) > 0:
                pemilik = utils.cari_record(semua_pengguna, "id_pengguna", tugas["id_pemilik"])
                if len(pemilik) > 0:
                    nama_pengirim = pemilik["nama"]

            if len(tugas) > 0:
                judul_tugas = tugas["judul_tugas"]
            else:
                judul_tugas = "(tugas dihapus)"

            hasil.append(utils.buat_record(
                id_undangan=u["id_anggota"],
                tugas=judul_tugas,
                dari=nama_pengirim
            ))
    return hasil


def menu_kolaborasi(pengguna):
    email_login = pengguna["email"]
    id_pengguna = pengguna["id_pengguna"]

    while True:
        utils.cetak_menu(
            "KOLABORASI & UNDANGAN",
            "Undangan Masuk (Terima / Tolak)",
            "Kirim Undangan ke Anggota",
            "Lihat & Keluarkan Anggota Tugas",
            "Kembali"
        )
        pilihan = utils.input_menu_angka(4)

        if pilihan == 1:
            masuk = daftar_undangan_masuk(email_login)
            print("\n--- Undangan Masuk ---")
            utils.cetak_table(masuk, ["id_undangan", "tugas", "dari"])
            if len(masuk) == 0:
                utils.jeda()
                continue

            print("Pilih nomor undangan (0 = batal)")
            nomor = utils.input_menu_angka(len(masuk), True)
            if nomor == 0:
                continue

            id_und = masuk[nomor - 1]["id_undangan"]
            utils.cetak_menu("JAWAB UNDANGAN", "Terima", "Tolak")
            jawab = utils.input_menu_angka(2)
            ok, pesan = jawab_undangan(id_und, email_login, jawab == 1)
            print(pesan)

        elif pilihan == 2:
            tugas_saya = []
            for t in baca_semua_tugas():
                if t["id_pemilik"] == id_pengguna:
                    tugas_saya.append(t)
            if len(tugas_saya) == 0:
                utils.tampilan_error("Kamu belum memiliki tugas.")
                continue

            print("\n--- Pilih Tugas ---")
            utils.cetak_table(tugas_saya, ["id_tugas", "judul_tugas", "tenggat_waktu"])
            print("Pilih nomor tugas (0 = batal)")
            nomor = utils.input_menu_angka(len(tugas_saya), True)
            if nomor == 0:
                continue

            email_tujuan = utils.input_wajib("Email anggota yang diundang : ")
            ok, pesan = kirim_undangan(tugas_saya[nomor - 1]["id_tugas"], email_login, email_tujuan)
            print(pesan)

        elif pilihan == 3:
            tugas_saya = []
            for t in baca_semua_tugas():
                if t["id_pemilik"] == id_pengguna:
                    tugas_saya.append(t)
            if len(tugas_saya) == 0:
                utils.tampilan_error("Kamu belum memiliki tugas.")
                continue

            print("\n--- Pilih Tugas ---")
            utils.cetak_table(tugas_saya, ["id_tugas", "judul_tugas"])
            print("Pilih nomor tugas (0 = batal)")
            nomor = utils.input_menu_angka(len(tugas_saya), True)
            if nomor == 0:
                continue

            id_tugas_pilih = tugas_saya[nomor - 1]["id_tugas"]
            ok, anggota_list = daftar_anggota(id_tugas_pilih, email_login)
            if not ok:
                utils.tampilan_error(anggota_list)
                continue

            print("\n--- Daftar Anggota ---")
            utils.cetak_table(anggota_list, ["nama", "email", "peran", "status_undangan"])
            if len(anggota_list) == 0:
                continue

            hapus = utils.input_optional("Masukkan email anggota yang ingin dikeluarkan (kosong = kembali) : ")
            if hapus != "":
                konf = utils.konfirmasi_hapus(hapus)
                ok_hapus, pesan = keluarkan_anggota(id_tugas_pilih, email_login, hapus, konf)
                print(pesan)

        else:
            return
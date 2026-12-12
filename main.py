import utils
import beranda
import label_status


# BACA DATA PENGGUNA

def baca_semua_pengguna():
    return utils.baca_data(utils.file_data("pengguna"), utils.KOLOM_PENGGUNA)


def email_sudah_terdaftar(email):
    semua_pengguna = baca_semua_pengguna()
    for pengguna in semua_pengguna:
        if pengguna["email"] == email:
            return True
    return False


def email_valid(email):
    jumlah_at = 0
    ada_titik = False

    for huruf in email:
        if huruf == "@":
            jumlah_at += 1
        elif huruf == ".":
            ada_titik = True

    if jumlah_at == 1 and ada_titik:
        return True
    else:
        return False


# REGISTER & LOGIN

def proses_register():
    print("\n=== REGISTER AKUN BARU ===")
    nama = utils.input_wajib("Nama lengkap : ")
    email = utils.input_wajib("Email        : ").lower()
    kata_sandi = utils.input_wajib("Kata sandi   : ")

    if not email_valid(email):
        utils.tampilan_error("Format email tidak valid.")
        return

    if len(kata_sandi) < 8:
        utils.tampilan_error("Kata sandi minimal 8 karakter.")
        return

    if email_sudah_terdaftar(email):
        utils.tampilan_error("Email sudah terdaftar.")
        return

    daftar_pengguna = baca_semua_pengguna()
    id_baru = utils.id_berikutnya(daftar_pengguna, "id_pengguna")

    record = utils.buat_record(
        id_pengguna=id_baru,
        nama=nama,
        email=email,
        kata_sandi=kata_sandi
    )
    utils.tambah_data(utils.file_data("pengguna"), utils.KOLOM_PENGGUNA, record)

    # Otomatis buatkan 3 label status awal untuk pengguna baru
    label_status.buat_label_awal(id_baru)
    print("Register berhasil! Silakan login.")


def proses_login():
    print("\n=== LOGIN STUDYSEAL ===")
    email = utils.input_wajib("Email      : ").lower()
    kata_sandi = utils.input_wajib("Kata sandi : ")

    semua_pengguna = baca_semua_pengguna()
    for pengguna in semua_pengguna:
        if pengguna["email"] == email and pengguna["kata_sandi"] == kata_sandi:
            print("Login berhasil. Selamat datang,", pengguna["nama"])
            return pengguna

    utils.tampilan_error("Email atau kata sandi salah.")
    return {}


# MENU UTAMA

def menu_utama(pengguna):
    id_pengguna = pengguna["id_pengguna"]

    while True:
        print("\n=== STUDYSEAL ===")
        print("Pengguna aktif:", pengguna["nama"])

        utils.cetak_menu(
            "MENU UTAMA",
            "Beranda (Daftar Tugas)",
            "Label Status Saya",
            "Jadwal Mata Kuliah",
            "Kelola Tugas",
            "Kolaborasi & Undangan",
            "Subtugas & Penugasan",
            "Status per Anggota",
            "Logout"
        )
        pilihan = utils.input_menu_angka(8)

        if pilihan == 1:
            beranda.menu_beranda(id_pengguna)

        elif pilihan == 2:
            label_status.menu_label(id_pengguna)

        elif pilihan == 3:
            print("Fitur Jadwal Mata Kuliah menunggu modul jadwal.py.")
            utils.jeda()

        elif pilihan == 4:
            print("Fitur Kelola Tugas menunggu modul tugas.py.")
            utils.jeda()

        elif pilihan == 5:
            print("Fitur Kolaborasi menunggu modul kolaborasi.py.")
            utils.jeda()

        elif pilihan == 6:
            print("Fitur Subtugas menunggu modul subtugas.py.")
            utils.jeda()

        elif pilihan == 7:
            print("Fitur Status per Anggota menunggu modul status.py.")
            utils.jeda()

        else:
            print("Anda telah logout.")
            return


# PROGRAM UTAMA

def main():
    utils.siapkan_folder_data()

    while True:
        utils.cetak_menu("SELAMAT DATANG DI STUDYSEAL", "Login", "Register", "Keluar")
        pilihan = utils.input_menu_angka(3)

        if pilihan == 1:
            pengguna_login = proses_login()
            if len(pengguna_login) > 0:
                menu_utama(pengguna_login)

        elif pilihan == 2:
            proses_register()

        else:
            print("Terima kasih telah menggunakan StudySEAL.")
            break

main()
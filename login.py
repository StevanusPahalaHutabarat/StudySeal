import utils
import label_status

sesi = False
pengguna_aktif = {}
name = ""
option = ""


def siapkan_database_pengguna():
    alamat = utils.file_data("pengguna")
    if utils.file_ada(alamat):
        return

    daftar = []
    if utils.file_ada("logindatabase.txt"):
        with open("logindatabase.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) != 3:
                    continue

                daftar.append(utils.buat_record(
                    id_pengguna=len(daftar) + 1,
                    nama=data[0],
                    email=data[1].strip().lower(),
                    kata_sandi=data[2].strip(),
                ))

    utils.simpan_data(alamat, utils.KOLOM_PENGGUNA, daftar)


def baca_semua_pengguna():
    siapkan_database_pengguna()
    return utils.baca_data(utils.file_data("pengguna"), utils.KOLOM_PENGGUNA)


def nama_terdaftar(name):
    pengguna = utils.cari_record(baca_semua_pengguna(), "nama", name)
    if len(pengguna) > 0:
        return True
    return False


def email_terdaftar(email):
    for p in baca_semua_pengguna():
        if p["email"].lower() == email.lower():
            return True
    return False


def login(name, email, password):
    global pengguna_aktif
    if not utils.email_valid(email):
        pengguna_aktif = {}
        print("Login Gagal: email harus memakai format nama@domain.com")
        return False

    pengguna = utils.cari_record(baca_semua_pengguna(), "nama", name)

    sukses = False
    if len(pengguna) > 0:
        if pengguna["email"].lower() == email.lower() and pengguna["kata_sandi"] == password:
            sukses = True

    if sukses:
        pengguna_aktif = pengguna
        print("Login Berhasil, Silakan Masuk")
    else:
        pengguna_aktif = {}
        print("Login Gagal, Silakan Coba Lagi")
    return sukses


def register(name, email, password):
    error = []

    if name == "":
        error.append("nama tidak boleh kosong")
    elif "," in name:
        error.append("nama tidak boleh memakai tanda koma")
    elif nama_terdaftar(name):
        error.append("nama sudah terdaftar")

    if not utils.email_valid(email):
        error.append("email harus memakai format nama@domain.com")
    elif "," in email:
        error.append("email tidak boleh memakai tanda koma")
    elif email_terdaftar(email):
        error.append("email sudah terdaftar")

    if len(password) < 8:
        error.append("kata sandi minimal 8 karakter")
    elif "," in password:
        error.append("kata sandi tidak boleh memakai tanda koma")

    if len(error) > 0:
        print("Register Gagal:")
        for pesan in error:
            print(pesan)
        return False

    daftar = baca_semua_pengguna()
    id_baru = utils.id_berikutnya(daftar, "id_pengguna")
    record = utils.buat_record(
        id_pengguna=id_baru,
        nama=name,
        email=email.lower(),
        kata_sandi=password,
    )
    utils.tambah_data(
        utils.file_data("pengguna"),
        utils.KOLOM_PENGGUNA,
        record,
    )
    label_status.buat_label_awal(id_baru)
    print("Register berhasil, silakan masuk")
    return True


def access(option):
    global name
    if option.lower() == "login":
        print("\n--- Masuk Akun StudySEAL ---")
        name = utils.input_optional("Masukkan Nama             : ")
        email = utils.input_optional("Masukkan email)          : ").lower()
        password = utils.input_optional("Masukkan Password         : ")
        return login(name, email, password)
    else:
        print("\n--- Daftar Akun StudySEAL ---")
        name = utils.input_optional("Masukkan Nama             : ")
        email = utils.input_optional("Masukkan Email           : ").lower()
        password = utils.input_optional("Masukkan Password     : ")
        register(name, email, password)
        return False


def begin():
    global option
    while True:
        option = utils.input_optional("Silahkan pilih Login/Register/Keluar : ")
        if option.lower() in ("login", "register", "keluar"):
            break
        utils.tampilan_error("Pilih Login, Register, atau Keluar.")


def logout():
    global sesi, pengguna_aktif
    sesi = False
    pengguna_aktif = {}
    print("Anda telah keluar.")


def fitur():
    if sesi == False:
        print("Akses ditolak, silakan login terlebih dahulu.")
    else:
        print("==== SELAMAT DATANG DI STUDY SEAL ====")


def jalankan_login():
    global sesi, pengguna_aktif
    sesi = False
    pengguna_aktif = {}
    siapkan_database_pengguna()

    while not sesi:
        begin()
        if option.lower() == "keluar":
            return {}
        sesi = access(option)

    fitur()
    return pengguna_aktif
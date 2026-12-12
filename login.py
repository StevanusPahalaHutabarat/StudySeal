import utils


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
                    email=data[1].strip(),
                    kata_sandi=data[2].strip(),
                ))

    utils.simpan_data(alamat, utils.KOLOM_PENGGUNA, daftar)


def baca_semua_pengguna():
    return utils.baca_data(utils.file_data("pengguna"), utils.KOLOM_PENGGUNA)


def nama_terdaftar(name):
    pengguna = utils.cari_record(baca_semua_pengguna(), "nama", name)
    return bool(pengguna)


def login(name, email, password):
    pengguna = utils.cari_record(baca_semua_pengguna(), "nama", name)
    sukses = bool(
        pengguna
        and pengguna["email"] == email
        and pengguna["kata_sandi"] == password
    )

    if sukses:
        print("Login Berhasil, Silakan Masuk")
    else:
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

    simbol = 0
    for huruf in email:
        if huruf == "@":
            simbol += 1

    if simbol != 1:
        error.append("email tidak valid")
    elif "," in email:
        error.append("email tidak boleh memakai tanda koma")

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
    record = utils.buat_record(
        id_pengguna=utils.id_berikutnya(daftar, "id_pengguna"),
        nama=name,
        email=email,
        kata_sandi=password,
    )
    utils.tambah_data(
        utils.file_data("pengguna"),
        utils.KOLOM_PENGGUNA,
        record,
    )
    print("Register berhasil, silakan masuk")
    return True

def access(option):
    global name
    if option.lower() == "login":
        name = utils.input_optional("Masukkan Nama : ")
        email = utils.input_optional("Masukkan Email : ")
        password = utils.input_optional("Masukan Password : ")
        return login(name, email, password)
    else:
        print("Masukan Username, Email, dan Password anda yang baru")
        name = utils.input_optional("Masukkan Nama : ")
        email = utils.input_optional("Masukkan Email : ")
        password = utils.input_optional("Masukan Password : ")
        register(name, email, password)
        return False

def begin():
    global option
    option = utils.input_optional("Silahkan pilih Login/Register : ")
    if option.lower() != "login" and option.lower() != "register":
        begin()

def logout():
    global sesi
    sesi = False
    print("Anda telah keluar.")

def fitur():
    if sesi == False:
        print("Akses ditolak, silakan login terlebih dahulu.")
    else:
        print("==== SELAMAT DATANG DI STUDY SEAL ====")

sesi = False
siapkan_database_pengguna()
while not sesi:
    begin()
    sesi = access(option)

fitur()

perintah = input("Ketik logout untuk keluar : ")
if perintah == "logout":
    logout()
    fitur()
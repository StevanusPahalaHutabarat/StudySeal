def nama_terdaftar(name):
    with open("logindatabase.txt","r") as file:
        for line in file:
            line = line.strip()
            data = line.split(",")
            if len(data) != 2:                           
                continue
            if data[0] == name:
                return True
    return False

def login(name,email,password):
    sukses = False
    with open("logindatabase.txt","r") as file:
        for line in file:
            line = line.strip()
            data = line.split(",")
            if len(data) != 2:                           
                continue
            a = data[0]
            b = data[1].strip()
            c = data[2].strip()
            if (a==name and b == email and password == c):
                sukses = True
                break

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

    file = open("logindatabase.txt", "a")
    file.write(name + "," + email + "," + password + "\n")
    file.close()
    print("Register berhasil, silakan masuk")
    return True

def access(option):
    global name
    if option.lower() == "login":
        name = input("Masukkan Nama : ")
        email = input("Masukkan Email : ")
        password = input("Masukan Password : ")
        return login(name,email,password)
    else:
        print("Masukan Username, Email, dan Password anda yang baru")
        name = input("Masukkan Nama : ")
        email = input("Masukkan Email : ")
        password = input("Masukan Password : ")
        register(name,email,password)
        return False

def begin():
    global option
    option = input("Silahkan pilih Login/Register : ")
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
while not sesi:
    begin()
    sesi = access(option)

fitur()

perintah = input("Ketik logout untuk keluar : ")
if perintah == "logout":
    logout()
    fitur()
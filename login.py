with open("logindatabase.txt","a") as file:             
    pass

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

def login(name,password):
    sukses = False
    with open("logindatabase.txt","r") as file:
        for line in file:
            line = line.strip()
            data = line.split(",")
            if len(data) != 2:                           
                continue
            a = data[0]
            b = data[1].strip()
            if (a==name and password == b):
                sukses = True
                break

    if sukses:
        print("Login Berhasil, Silakan Masuk")
    else:
        print("Login Gagal, Silakan Coba Lagi")
    return sukses                                        

def register(name,password):
    if name == "":                                     
        print("Register Gagal, nama tidak boleh kosong")
        return False
    if "," in name or "," in password:
        print("Register Gagal, tidak boleh memakai tanda koma")
        return False
    if len(password) < 8:
        print("Register Gagal, kata sandi minimal 8 karakter")
        return False
    if nama_terdaftar(name):
        print("Register Gagal, nama sudah terdaftar")
        return False

    with open("logindatabase.txt","a") as file:
        file.write(name+","+password+"\n")
    print("Register berhasil, silakan masuk")
    return True

def access(option):
    global name
    if option == "Login":
        name = input("Masukkan Nama : ")
        password = input("Masukan Password : ")
        return login(name,password)
    else:
        print("Masukan Username dan Password anda yang baru")
        name = input("Masukkan Nama : ")
        password = input("Masukan Password : ")
        register(name,password)
        return False

def begin():
    global option
    option = input("Silahkan pilih Login/Register : ")
    if option != "Login" and option != "Register":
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
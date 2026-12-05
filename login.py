def login(name,password):
    sukses = False
    with open("logindatabase.txt","r") as file:
        for line in file:
            line = line.strip()
            if not line or "," not in line:
                continue
            a,b = line.split(",")
            b = b.strip()
            if (a==name and password == b):
                sukses = True
                break

    if sukses:
        print("Login Berhasil, Silakan Masuk")
    else:
        print("Login Gagal, Silakan Coba Lagi")

def register(name,password):
    with open("logindatabase.txt","a") as file:
        file.write("\n"+name+","+password)

def access(option):
    global name
    if option == "Login":
        name = input("Masukkan Nama : ")
        password = input("Masukan Password : ")
        login(name,password)
    else:
        print("Masukan Username dan Password anda yang baru")
        name = input("Masukkan Nama : ")
        password = input("Masukan Password : ")
        register(name,password)
        print("Register berhasil, silakan masuk")

def begin():
    global option
    option = input("Silahkan pilih Login/Register : ")
    if option != "Login" and option != "Register":
        begin()

begin()
access(option)




print("==== SELAMAT DATANG DI STUDY SEAL ====")

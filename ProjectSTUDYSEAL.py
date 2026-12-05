#Manajemen Akun
#Sistem dapat mendaftarkan akun baru dengan nama, email unik, dan kata sandi (minimal 8 karakter)
#Sistem dapat memeriksa email dan kata sandi saat pengguna masuk, serta menampilkan pesan kesalahan jika data tidak cocok
#Sistem dapat mengakhiri sesi pengguna saat pengguna keluar
#Sistem dapat menolak akses ke fitur bagi pengguna yang belum masuk

def login(name,password):
    sukses = False
    file = open("logindatabase.txt","r")
    for line in file :
        a,b = line.split(",")
        b = b.strip()
        if name == a and password == b:
            sukses = True
            break
    file.close()

    if sukses:
        print("Login Berhasil, Silakan Masuk")
    else:
        print("Login Gagal, Silakan Coba Lagi")

def register(name,password):
    file = open("logindatabase.txt","a")
    file.write("\n"+name+","+password)
    file.close()



print("==== SELAMAT DATANG DI STUDY SEAL ====")

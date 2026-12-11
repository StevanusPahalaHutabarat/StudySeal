from datetime import datetime
import os

with open("tugasdatabase.txt", "a") as file:
    pass


def ambilSemuaTugas():
    daftarTugas = []
    with open("tugasdatabase.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) != 7:
                continue
            daftarTugas.append(data)
    return daftarTugas


def simpanSemuaTugas(daftarTugas):
    with open("tugasdatabase.txt", "w") as file:
        for data in daftarTugas:
            file.write(data[0] + "," + data[1] + "," + data[2] + ",")
            file.write(data[3] + "," + data[4] + "," + data[5] + ",")
            file.write(data[6] + "\n")


def jadwalMilikPemilik(idJadwal, pemilik):
    if not os.path.exists("jadwaldatabase.txt"):
        return False

    with open("jadwaldatabase.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) == 7 and data[0] == idJadwal and data[1] == pemilik:
                return True
    return False


def idTugasBaru(daftarTugas):
    idBaru = 1
    for data in daftarTugas:
        if data[0].isdigit():
            idData = int(data[0])
            if idData >= idBaru:
                idBaru = idData + 1
    return str(idBaru)


def deadlineValid(deadline):
    try:
        datetime.strptime(deadline, "%Y-%m-%d %H:%M")
        return True
    except ValueError:
        return False


def dataTugasValid(judulTugas, deskripsi, deadline):
    if judulTugas == "" or deadline == "":
        print("Tugas gagal disimpan, judul dan deadline tidak boleh kosong")
        return False
    if not deadlineValid(deadline):
        print("Tugas gagal disimpan, gunakan format YYYY-MM-DD HH:MM")
        return False
    if "," in judulTugas or "," in deskripsi:
        print("Tugas gagal disimpan, judul dan deskripsi tidak boleh memakai koma")
        return False
    return True


def tugasUntukJadwal(idJadwal, pemilik):
    daftarTugas = ambilSemuaTugas()
    tugasJadwal = []
    for data in daftarTugas:
        if data[1] == idJadwal and data[5] == pemilik:
            tugasJadwal.append(data)


    for i in range(len(tugasJadwal)):
        for j in range(i + 1, len(tugasJadwal)):
            if tugasJadwal[j][4] < tugasJadwal[i][4]:
                sementara = tugasJadwal[i]
                tugasJadwal[i] = tugasJadwal[j]
                tugasJadwal[j] = sementara
    return tugasJadwal


def lihatTugas(idJadwal, pemilik):
    tugasJadwal = tugasUntukJadwal(idJadwal, pemilik)
    print("\n==== DAFTAR TUGAS ====")
    if len(tugasJadwal) == 0:
        print("Belum ada tugas untuk mata kuliah ini.")
        return

    for data in tugasJadwal:
        print("ID Tugas    : " + data[0])
        print("Judul       : " + data[2])
        print("Deskripsi   : " + data[3])
        print("Deadline     : " + data[4])
        print("Status      : " + data[6])
        print("---------------------------")


def tambahTugas(idJadwal, pemilik):
    if not jadwalMilikPemilik(idJadwal, pemilik):
        print("Jadwal tidak ditemukan atau bukan milik akun ini.")
        return False

    print("\n==== TAMBAH TUGAS ====")
    judulTugas = input("Judul tugas : ").strip()
    deskripsi = input("Deskripsi (boleh kosong) : ").strip()
    deadline = input("Deadline (YYYY-MM-DD HH:MM) : ").strip()

    if not dataTugasValid(judulTugas, deskripsi, deadline):
        return False

    daftarTugas = ambilSemuaTugas()
    idBaru = idTugasBaru(daftarTugas)
    dataBaru = [idBaru, idJadwal, judulTugas, deskripsi, deadline, pemilik, "belum selesai"]
    daftarTugas.append(dataBaru)
    simpanSemuaTugas(daftarTugas)
    print("Tugas berhasil ditambahkan.")
    return True


def editTugas(idJadwal, pemilik):
    lihatTugas(idJadwal, pemilik)
    idPilihan = input("Masukkan ID tugas yang ingin diedit : ").strip()
    daftarTugas = ambilSemuaTugas()

    for data in daftarTugas:
        if data[0] == idPilihan and data[1] == idJadwal and data[5] == pemilik:
            print("Masukkan data tugas yang baru.")
            judulTugas = input("Judul tugas : ").strip()
            deskripsi = input("Deskripsi (boleh kosong) : ").strip()
            deadline = input("Deadline (YYYY-MM-DD HH:MM) : ").strip()

            if not dataTugasValid(judulTugas, deskripsi, deadline):
                return False

            data[2] = judulTugas
            data[3] = deskripsi
            data[4] = deadline
            simpanSemuaTugas(daftarTugas)
            print("Tugas berhasil diubah.")
            return True

    print("Tugas tidak ditemukan atau bukan milik jadwal ini.")
    return False


def hapusTugas(idJadwal, pemilik):
    lihatTugas(idJadwal, pemilik)
    idPilihan = input("Masukkan ID tugas yang ingin dihapus : ").strip()
    daftarTugas = ambilSemuaTugas()
    tugasDitemukan = False

    for data in daftarTugas:
        if data[0] == idPilihan and data[1] == idJadwal and data[5] == pemilik:
            tugasDitemukan = True

    if not tugasDitemukan:
        print("Tugas tidak ditemukan atau bukan milik jadwal ini.")
        return False

    konfirmasi = input("Yakin ingin menghapus tugas ini? (Y/N) : ").strip()
    if konfirmasi != "Y" and konfirmasi != "y":
        print("Penghapusan tugas dibatalkan.")
        return False

    tugasBaru = []
    for data in daftarTugas:
        if data[0] != idPilihan or data[1] != idJadwal or data[5] != pemilik:
            tugasBaru.append(data)

    simpanSemuaTugas(tugasBaru)
    print("Tugas berhasil dihapus.")
    return True


def ubahStatusTugas(idJadwal, pemilik):
    lihatTugas(idJadwal, pemilik)
    idPilihan = input("Masukkan ID tugas : ").strip()
    daftarTugas = ambilSemuaTugas()

    for data in daftarTugas:
        if data[0] == idPilihan and data[1] == idJadwal and data[5] == pemilik:
            print("1. Belum selesai")
            print("2. Selesai")
            pilihanStatus = input("Pilih status : ").strip()
            if pilihanStatus == "1":
                data[6] = "belum selesai"
            elif pilihanStatus == "2":
                data[6] = "selesai"
            else:
                print("Pilihan status tidak tersedia.")
                return False

            simpanSemuaTugas(daftarTugas)
            print("Status tugas berhasil diubah.")
            return True

    print("Tugas tidak ditemukan atau bukan milik jadwal ini.")
    return False


def menuTugas(idJadwal, pemilik, namaMatkul):
    if not jadwalMilikPemilik(idJadwal, pemilik):
        print("Jadwal tidak ditemukan atau bukan milik akun ini.")
        return

    pilihan = ""
    while pilihan != "6":
        print("\n==== MENU TUGAS: " + namaMatkul + " ====")
        print("1. Lihat tugas")
        print("2. Tambah tugas")
        print("3. Edit tugas")
        print("4. Hapus tugas")
        print("5. Ubah status tugas")
        print("6. Kembali")
        pilihan = input("Pilih menu : ").strip()

        if pilihan == "1":
            lihatTugas(idJadwal, pemilik)
        elif pilihan == "2":
            tambahTugas(idJadwal, pemilik)
        elif pilihan == "3":
            editTugas(idJadwal, pemilik)
        elif pilihan == "4":
            hapusTugas(idJadwal, pemilik)
        elif pilihan == "5":
            ubahStatusTugas(idJadwal, pemilik)
        elif pilihan == "6":
            print("Kembali ke menu jadwal.")
        else:
            print("Pilihan tidak tersedia, silakan coba lagi.")


def pilihJadwalTugas(pemilik):
    if not os.path.exists("jadwaldatabase.txt"):
        print("Belum ada jadwal mata kuliah.")
        return

    jadwalKuliah = []
    with open("jadwaldatabase.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) == 7 and data[1] == pemilik:
                jadwalKuliah.append(data)

    if len(jadwalKuliah) == 0:
        print("Belum ada jadwal mata kuliah untuk akun ini.")
        return

    print("\n==== PILIH JADWAL MATA KULIAH ====")
    for data in jadwalKuliah:
        print(data[0] + ". " + data[2] + " - " + data[3])

    idPilihan = input("Masukkan ID jadwal : ").strip()
    for data in jadwalKuliah:
        if data[0] == idPilihan:
            menuTugas(data[0], pemilik, data[2])
            return
    print("ID jadwal tidak ditemukan.")


pilihJadwalTugas("test")

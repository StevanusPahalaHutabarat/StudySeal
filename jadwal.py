import os
from tugas import pilihJadwalTugas

with open("jadwaldatabase.txt", "a") as file:
    pass

daftarHari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def ambilSemuaJadwal():
    jadwalKuliah = []
    with open("jadwaldatabase.txt", "r") as file:
        for line in file:
            line = line.strip()
            data = line.split(",")
            if len(data) != 7:
                continue
            jadwalKuliah.append(data)
    return jadwalKuliah


def simpanSemuaJadwal(jadwalKuliah):
    with open("jadwaldatabase.txt", "w") as file:
        for data in jadwalKuliah:
            file.write(data[0] + "," + data[1] + "," + data[2] + ",")
            file.write(data[3] + "," + data[4] + "," + data[5] + ",")
            file.write(data[6] + "\n")


def hapusTugasDariJadwal(idJadwal):
    if not os.path.exists("tugasdatabase.txt"):
        return

    daftarTugas = []
    with open("tugasdatabase.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) < 2 or data[1] != idJadwal:
                daftarTugas.append(line)

    with open("tugasdatabase.txt", "w") as file:
        for line in daftarTugas:
            if line.endswith("\n"):
                file.write(line)
            else:
                file.write(line + "\n")


def waktuValid(waktu):
    bagian = waktu.split(":")
    if len(bagian) != 2:
        return False
    if not bagian[0].isdigit() or not bagian[1].isdigit():
        return False
    if len(bagian[0]) != 2 or len(bagian[1]) != 2:
        return False

    jam = int(bagian[0])
    menit = int(bagian[1])
    if jam < 0 or jam > 23:
        return False
    if menit < 0 or menit > 59:
        return False
    return True


def dataJadwalValid(pemilik, namaMatkul, hari, jamMulai, jamSelesai, ruangan):
    if pemilik == "" or namaMatkul == "" or hari == "":
        print("Jadwal gagal disimpan, nama matkul dan hari tidak boleh kosong")
        return False
    if jamMulai == "" or jamSelesai == "":
        print("Jadwal gagal disimpan, jam mulai dan jam selesai tidak boleh kosong")
        return False
    if hari not in daftarHari:
        print("Jadwal gagal disimpan, hari tidak sesuai")
        return False
    if not waktuValid(jamMulai) or not waktuValid(jamSelesai):
        print("Jadwal gagal disimpan, gunakan format jam HH:MM")
        return False
    if jamSelesai <= jamMulai:
        print("Jadwal gagal disimpan, jam selesai harus lebih akhir")
        return False
    if "," in pemilik or "," in namaMatkul or "," in ruangan:
        print("Jadwal gagal disimpan, tidak boleh memakai tanda koma")
        return False
    return True


def idJadwalBaru(jadwalKuliah):
    idBaru = 1
    for data in jadwalKuliah:
        if data[0].isdigit():
            idData = int(data[0])
            if idData >= idBaru:
                idBaru = idData + 1
    return str(idBaru)


def lihatJadwal(pemilik):
    jadwalKuliah = ambilSemuaJadwal()
    adaJadwal = False

    print("\n==== JADWAL MATA KULIAH ====")
    for data in jadwalKuliah:
        if data[1] == pemilik:
            print("ID Jadwal   : " + data[0])
            print("Mata Kuliah : " + data[2])
            print("Hari        : " + data[3])
            print("Jam         : " + data[4] + " - " + data[5])
            print("Ruangan     : " + data[6])
            print("---------------------------")
            adaJadwal = True

    if not adaJadwal:
        print("Belum ada jadwal mata kuliah.")


def tambahJadwal(pemilik):
    print("\n==== TAMBAH JADWAL ====")
    namaMatkul = input("Nama mata kuliah : ").strip()
    hari = input("Hari : ").strip()
    jamMulai = input("Jam mulai (HH:MM) : ").strip()
    jamSelesai = input("Jam selesai (HH:MM) : ").strip()
    ruangan = input("Ruangan (boleh kosong) : ").strip()

    if not dataJadwalValid(pemilik, namaMatkul, hari, jamMulai, jamSelesai, ruangan):
        return False

    jadwalKuliah = ambilSemuaJadwal()
    idBaru = idJadwalBaru(jadwalKuliah)
    dataBaru = [idBaru, pemilik, namaMatkul, hari, jamMulai, jamSelesai, ruangan]
    jadwalKuliah.append(dataBaru)
    simpanSemuaJadwal(jadwalKuliah)
    print("Jadwal berhasil ditambahkan.")
    return True


def editJadwal(pemilik):
    lihatJadwal(pemilik)
    idPilihan = input("Masukkan ID jadwal yang ingin diedit : ").strip()
    jadwalKuliah = ambilSemuaJadwal()
    jadwalDitemukan = False

    for data in jadwalKuliah:
        if data[0] == idPilihan and data[1] == pemilik:
            jadwalDitemukan = True
            print("Masukkan data jadwal yang baru.")
            namaMatkul = input("Nama mata kuliah : ").strip()
            hari = input("Hari : ").strip()
            jamMulai = input("Jam mulai (HH:MM) : ").strip()
            jamSelesai = input("Jam selesai (HH:MM) : ").strip()
            ruangan = input("Ruangan (boleh kosong) : ").strip()

            if not dataJadwalValid(pemilik, namaMatkul, hari, jamMulai, jamSelesai, ruangan):
                return False

            data[2] = namaMatkul
            data[3] = hari
            data[4] = jamMulai
            data[5] = jamSelesai
            data[6] = ruangan
            simpanSemuaJadwal(jadwalKuliah)
            print("Jadwal berhasil diubah.")
            return True

    if not jadwalDitemukan:
        print("Jadwal tidak ditemukan atau bukan milik akun ini.")
    return False


def hapusJadwal(pemilik):
    lihatJadwal(pemilik)
    idPilihan = input("Masukkan ID jadwal yang ingin dihapus : ").strip()
    jadwalKuliah = ambilSemuaJadwal()
    jadwalDitemukan = False

    for data in jadwalKuliah:
        if data[0] == idPilihan and data[1] == pemilik:
            jadwalDitemukan = True

    if not jadwalDitemukan:
        print("Jadwal tidak ditemukan atau bukan milik akun ini.")
        return False

    konfirmasi = input("Yakin ingin menghapus jadwal ini? (Y/N) : ").strip()
    if konfirmasi != "Y" and konfirmasi != "y":
        print("Penghapusan jadwal dibatalkan.")
        return False

    jadwalBaru = []
    for data in jadwalKuliah:
        if data[0] != idPilihan or data[1] != pemilik:
            jadwalBaru.append(data)

    simpanSemuaJadwal(jadwalBaru)
    hapusTugasDariJadwal(idPilihan)
    print("Jadwal berhasil dihapus.")
    return True


def menuJadwal(pemilik):
    pilihan = ""
    while pilihan != "6":
        print("\n==== MENU JADWAL STUDYSEAL ====")
        print("1. Lihat jadwal")
        print("2. Tambah jadwal")
        print("3. Edit jadwal")
        print("4. Hapus jadwal")
        print("5. Kelola tugas per jadwal")
        print("6. Kembali / Logout")
        pilihan = input("Pilih menu : ").strip()

        if pilihan == "1":
            lihatJadwal(pemilik)
        elif pilihan == "2":
            tambahJadwal(pemilik)
        elif pilihan == "3":
            editJadwal(pemilik)
        elif pilihan == "4":
            hapusJadwal(pemilik)
        elif pilihan == "5":
            pilihJadwalTugas(pemilik)
        elif pilihan == "6":
            print("Kembali ke menu login.")
        else:
            print("Pilihan tidak tersedia, silakan coba lagi.")


menuJadwal("test")
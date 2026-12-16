import os
import time

# root
KOLOM_PENGGUNA = ("id_pengguna", "nama", "email", "kata_sandi")
KOLOM_JADWAL = ("id_jadwal", "id_pemilik", "nama_matkul", "hari", "jam_mulai", "jam_selesai", "ruangan")
KOLOM_TUGAS = ("id_tugas", "id_jadwal", "id_pemilik", "judul_tugas", "dekripsi", "tenggat_waktu", "status_tugas")
KOLOM_ANGGOTA = ("id_anggota", "id_tugas", "id_pengguna", "peran", "status_undangan", "tanggal_undangan", "tanggal_bergabung")
KOLOM_SUBTUGAS = ("id_subtugas", "id_tugas", "id_anggota", "id_label_status", "nama_subtugas", "dekripsi", "tenggat_waktu", "waktu_pembaruan")
KOLOM_LABEL = ("id_label_status", "id_pemilik", "nama_label_status", "warna")

# global variable
FOLDER_DATA = "data"
jumlah_error = 0
jumlah_berhasil = 0
jumlah_gagal = 0

def file_data(nama):
    if os.path.exists(FOLDER_DATA):
        return FOLDER_DATA + "/" + nama + ".txt"
    return FOLDER_DATA + "_" + nama + ".txt"

# TAMPILAN DAN INPUT

def tampilan_error(pesan, awalan="[ERROR]"):
    global jumlah_error
    jumlah_error += 1
    print(awalan, pesan)

def cetak_menu(judul, *pilihan):
    print(f"\n=== {judul} ===")
    for i, item in enumerate(pilihan, 1):
        print(f"{i}. {item}")

def buat_record(**data):
    return data

def semua_angka(text):
    return text.isdigit()

def kapital_awal(text):
    return text.strip().capitalize()

def input_optional(pesan):
    while True:
        text = input(pesan).strip()
        if "|" in text:
            tampilan_error("karakter | tidak diperbolehkan")
        else:
            return text

def input_wajib(pesan):
    while True:
        text = input_optional(pesan)
        if text != "":
            return text
        tampilan_error("isian ini tidak boleh kosong")

def input_menu_angka(jumlah_pilihan, nol_batas=False):
    if nol_batas:
        batas_bawah = 0
    else:
        batas_bawah = 1

    while True:
        text = input("Pilih (angka) : ").strip()
        if not semua_angka(text):
            tampilan_error("Masukkan angka saja.")
        else:
            angka = int(text)
            if angka >= batas_bawah and angka <= jumlah_pilihan:
                return angka
            else:
                tampilan_error(f"Pilihan harus antara {batas_bawah} dan {jumlah_pilihan}.")

def konfirmasi_hapus(nama_item="data ini"):
    while True:
        jawaban = input(f"Yakin menghapus '{nama_item}'? (Y/n) : ").strip().lower()
        if jawaban == "y" or jawaban == "":
            return True
        elif jawaban == "n":
            return False
        else:
            tampilan_error("Jawab dengan y atau n.")

def email_valid(email):
    if " " in email or "," in email or "|" in email:
        return False

    bagian = email.split("@")
    if len(bagian) != 2:
        return False

    nama_user = bagian[0]
    domain = bagian[1]

    if nama_user == "":
        return False
    if not domain.endswith(".com"):
        return False

    nama_domain = domain[:-4]
    if nama_domain == "" or nama_domain.startswith(".") or nama_domain.endswith("."):
        return False

    return True

def cetak_table(data, kolom_tampil):
    if len(data) == 0:
        print("(belum ada data)")
        return

    lebar = [len("No")]
    for kolom in kolom_tampil:
        lebar.append(len(kolom))

    nomor = 1
    for baris in data:
        if len(str(nomor)) > lebar[0]:
            lebar[0] = len(str(nomor))
        for i in range(len(kolom_tampil)):
            isi = str(baris[kolom_tampil[i]])
            if isi == "":
                isi = "-"
            if len(isi) > lebar[i + 1]:
                lebar[i + 1] = len(isi)
        nomor += 1

    garis = "+"
    for p in lebar:
        garis = garis + "-" * (p + 2) + "+"

    print(garis)
    header = "| " + "No".ljust(lebar[0]) + " |"
    for i in range(len(kolom_tampil)):
        header = header + " " + kolom_tampil[i].ljust(lebar[i + 1]) + " |"
    print(header)
    print(garis)

    nomor = 1
    for baris in data:
        teks_baris = "| " + str(nomor).ljust(lebar[0]) + " |"
        for i in range(len(kolom_tampil)):
            isi = str(baris[kolom_tampil[i]])
            if isi == "":
                isi = "-"
            teks_baris = teks_baris + " " + isi.ljust(lebar[i + 1]) + " |"
        print(teks_baris)
        nomor += 1
    print(garis)

def jeda():
    input("Tekan Enter untuk lanjut...")

# VALIDASI TANGGAL & JAM

def tanggal_valid(text):
    if len(text) != 10:
        return False

    if text[4] != "-" or text[7] != "-":
        return False

    tahun = text[0:4]
    bulan = text[5:7]
    hari = text[8:10]

    if not semua_angka(tahun):
        return False
    if not semua_angka(bulan):
        return False
    if not semua_angka(hari):
        return False

    angka_bulan = int(bulan)
    angka_hari = int(hari)

    if angka_bulan < 1 or angka_bulan > 12:
        return False
    if angka_hari < 1 or angka_hari > 31:
        return False

    return True

def jam_valid(text):
    if len(text) != 5:
        return False

    if text[2] != ":":
        return False

    jam = text[0:2]
    menit = text[3:5]

    if not semua_angka(jam) or not semua_angka(menit):
        return False

    angka_jam = int(jam)
    angka_menit = int(menit)

    if angka_jam < 0 or angka_jam > 23:
        return False

    if angka_menit < 0 or angka_menit > 59:
        return False

    return True

def validasi_tanggal_jam(tanggal, jam):
    return tanggal_valid(tanggal) and jam_valid(jam)

def jam_ke_menit(jam):
    return int(jam[0:2]) * 60 + int(jam[3:5])

def tanggal_hari_ini():
    return time.strftime("%Y-%m-%d")

def waktu_sekarang():
    return time.strftime("%Y-%m-%d %H:%M")

def hitung_hari(tanggal):
    return int(tanggal[0:4]) * 365 + int(tanggal[5:7]) * 30 + int(tanggal[8:10])

# OPERASI FILE

def file_ada(nama_file):
    return os.path.isfile(nama_file)

def gabung(daftar_nilai, pemisah="|"):
    text_nilai = []
    for item in daftar_nilai:
        text_nilai.append(str(item))
    return pemisah.join(text_nilai)

def siapkan_folder_data():
    daftar_table = (
        ("pengguna", KOLOM_PENGGUNA),
        ("jadwal", KOLOM_JADWAL),
        ("tugas", KOLOM_TUGAS),
        ("anggota", KOLOM_ANGGOTA),
        ("subtugas", KOLOM_SUBTUGAS),
        ("label", KOLOM_LABEL)
    )

    for nama, kolom in daftar_table:
        alamat = file_data(nama)
        if not file_ada(alamat):
            simpan_data(alamat, kolom, [])

def baca_data(nama_file, kolom):
    if not file_ada(nama_file):
        return []

    hasil = []
    with open(nama_file, "r") as f:
        semua_baris = f.readlines()

    for i in range(1, len(semua_baris)):
        baris = semua_baris[i].strip()
        nilai = baris.split("|")

        if len(nilai) != len(kolom):
            continue

        record = {}
        for j in range(len(kolom)):
            nama_kolom = kolom[j]
            isi_data = nilai[j]

            if nama_kolom[0:3] == "id_" and isi_data != "":
                record[nama_kolom] = int(isi_data)
            else:
                record[nama_kolom] = isi_data

        hasil.append(record)

    return hasil

def simpan_data(nama_file, kolom, data):
    baris_file = [gabung(kolom) + "\n"]

    for record in data:
        nilai = []
        for k in kolom:
            nilai.append(record[k])
        baris_file.append(gabung(nilai) + "\n")

    with open(nama_file, "w") as f:
        f.writelines(baris_file)

def tambah_data(nama_file, kolom, record):
    if not file_ada(nama_file):
        simpan_data(nama_file, kolom, [record])
        return

    nilai = []
    for k in kolom:
        nilai.append(record[k])

    with open(nama_file, "a") as f:
        f.write(gabung(nilai) + "\n")

def id_berikutnya(daftar, kunci):
    terbesar = 0
    for record in daftar:
        if record[kunci] > terbesar:
            terbesar = record[kunci]

    return terbesar + 1

def cari_record(daftar, kunci, nilai):
    for record in daftar:
        if record[kunci] == nilai:
            return record
    return {}

def apakah_pemilik_tugas(id_pengguna, id_tugas):
    daftar_tugas = baca_data(file_data("tugas"), KOLOM_TUGAS)
    tugas = cari_record(daftar_tugas, "id_tugas", id_tugas)
    if len(tugas) == 0:
        return False

    if tugas["id_pemilik"] == id_pengguna:
        return True
    else:
        return False
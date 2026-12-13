import utils

def ambil_data(nama, kolom):
    return utils.baca_data(utils.file_data(nama), kolom)

def simpan_subtugas(data):
    utils.simpan_data(
        utils.file_data("subtugas"),
        utils.KOLOM_SUBTUGAS,
        data
    )

def daftar_anggota_tugas(id_tugas):
    anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)
    hasil = []

    for item in anggota: 
        if item["id_tugas"] == id_tugas:
            hasil.append(item)

    return hasil

def daftar_label():
    return ambil_data("label", utils.KOLOM_LABEL)

def nama_anggota(daftar_pengguna, id_pengguna):
    pengguna = utils.cari.record(
        daftar_pengguna, "id_pengguna", id_pengguna
    )
    if pengguna:
        return pengguna("nama")
    return "pengguna ID " + str(id_pengguna)

def nama_label(daftar_label, id_label):
    if id_label == "":
        return "-"

    label = utils.cari_record(
        daftar_label, "id_label_status", id_label
    )
    if label:
        return label["nama_label_status"]
    return "-"

def pilih_record(data, kunci_id, judul):
    if len(data) == 0:
        print("Belun ada", judul + ",")
        return None

    for item in data:
        print(
            item[kunci_id], "-",
            item.get("nama_subtugas", item.get("nama", "-"))
        )

    id_pilihan = input("Masukkan ID: ").strip()
    
    if not utils.semua_angka(id_pilihan):
        utils.tampilan_error("ID harus berupa angka.")
        return None
    
    hasil = utils.cari_record(data, kunci_id, int(id_pilihan))
    if not hasil:
            utils.tampilan_error(judul.capitalize() + " tidak ditemukan.")
            return None
    
    return hasil
    
    
def tampilkan_subtugas(id_tugas):
        subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
        anggota = ambil_data("anggota", utils.KOLOM_ANGGOTA)
        pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)
        label = daftar_label()
    
        hasil = []
        for item in subtugas:
            if item["id_tugas"] == id_tugas:
                hasil.append(item)
    
        print("\n=== DAFTAR SUBTUGAS ===")
        if not hasil:
            print("Belum ada subtugas untuk tugas ini.")
            return
    
        for item in hasil:
            data_anggota = utils.cari_record(
                anggota, "id_anggota", item["id_anggota"]
            ) if item["id_anggota"] != "" else {}
    
            nama_penanggung = "-"
            if data_anggota:
                nama_penanggung = nama_anggota(
                    pengguna, data_anggota["id_pengguna"]
                )
    
            print("------------------------------")
            print("ID Subtugas       :", item["id_subtugas"])
            print("Nama              :", item["nama_subtugas"])
            print("Deskripsi         :", item["dekripsi"])
            print("Tenggat           :", item["tenggat_waktu"])
            print("Penanggung jawab  :", nama_penanggung)
            print("Status            :", nama_label(label, item["id_label_status"]))
    
    
def tambah_subtugas(id_tugas):
        subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
        tugas = ambil_data("tugas", utils.KOLOM_TUGAS)
    
        if not utils.cari_record(tugas, "id_tugas", id_tugas):
            utils.tampilan_error("Tugas utama tidak ditemukan.")
            return
    
        print("\n=== TAMBAH SUBTUGAS ===")
        nama = utils.input_wajib("Nama subtugas: ")
        deskripsi = utils.input_optional("Deskripsi: ")
        tenggat = utils.input_wajib("Tenggat waktu (YYYY-MM-DD): ")
    
        if not utils.tanggal_valid(tenggat):
            utils.tampilan_error("Format tenggat harus YYYY-MM-DD.")
            return
    
        record = utils.buat_record(
            id_subtugas=utils.id_berikutnya(subtugas, "id_subtugas"),
            id_tugas=id_tugas,
            id_anggota="",
            id_label_status="",
            nama_subtugas=nama,
            dekripsi=deskripsi,
            tenggat_waktu=tenggat,
            waktu_pembaruan=utils.waktu_sekarang()
        )
    
        utils.tambah_data(
            utils.file_data("subtugas"),
            utils.KOLOM_SUBTUGAS,
            record
        )
        print("Subtugas berhasil ditambahkan dan disimpan.")
    
    
def edit_subtugas(id_tugas):
        subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
        pilihan = [x for x in subtugas if x["id_tugas"] == id_tugas]
        tugas = pilih_record(pilihan, "id_subtugas", "subtugas")
    
        if tugas is None:
            return
    
        print("Kosongkan input jika tidak ingin mengubah nilai.")
        nama = utils.input_optional("Nama baru: ")
        deskripsi = utils.input_optional("Deskripsi baru: ")
        tenggat = utils.input_optional("Tenggat baru (YYYY-MM-DD): ")
    
        if nama:
            tugas["nama_subtugas"] = nama
        if deskripsi:
            tugas["dekripsi"] = deskripsi
        if tenggat:
            if not utils.tanggal_valid(tenggat):
                utils.tampilan_error("Format tenggat harus YYYY-MM-DD.")
                return
            tugas["tenggat_waktu"] = tenggat
    
        tugas["waktu_pembaruan"] = utils.waktu_sekarang()
        simpan_subtugas(subtugas)
        print("Subtugas berhasil diperbarui.")
    
    
def hapus_subtugas(id_tugas):
        subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
        pilihan = [x for x in subtugas if x["id_tugas"] == id_tugas]
        tugas = pilih_record(pilihan, "id_subtugas", "subtugas")
    
        if tugas is None:
            return
    
        if utils.konfirmasi_hapus(tugas["nama_subtugas"]):
            subtugas.remove(tugas)
            simpan_subtugas(subtugas)
            print("Subtugas berhasil dihapus.")
    
    
def penugasan_subtugas(id_tugas):
        subtugas = ambil_data("subtugas", utils.KOLOM_SUBTUGAS)
        pilihan = [x for x in subtugas if x["id_tugas"] == id_tugas]
        tugas = pilih_record(pilihan, "id_subtugas", "subtugas")
    
        if tugas is None:
            return
    
        anggota = daftar_anggota_tugas(id_tugas)
        pengguna = ambil_data("pengguna", utils.KOLOM_PENGGUNA)
    
        if not anggota:
            print("Belum ada anggota yang menerima undangan pada tugas ini.")
            return
    
        print("\n=== DAFTAR ANGGOTA ===")
        for item in anggota:
            print(
                item["id_anggota"], ".",
                nama_anggota(pengguna, item["id_pengguna"]),
                "- Peran:", item["peran"]
            )
    
        id_pilihan = input("Masukkan ID anggota: ").strip()
        if not utils.semua_angka(id_pilihan):
            utils.tampilan_error("ID anggota harus berupa angka.")
            return
    
        anggota_pilihan = utils.cari_record(
            anggota, "id_anggota", int(id_pilihan)
        )
        if not anggota_pilihan:
            utils.tampilan_error("Anggota tidak ditemukan.")
            return
    
        tugas["id_anggota"] = anggota_pilihan["id_anggota"]
        # Status dikosongkan agar anggota yang baru ditugaskan memilih statusnya.
        tugas["id_label_status"] = ""
        tugas["waktu_pembaruan"] = utils.waktu_sekarang()
    
        simpan_subtugas(subtugas)
        print(
            "Subtugas berhasil diberikan kepada",
            nama_anggota(pengguna, anggota_pilihan["id_pengguna"])
        )
    
    
def main(id_pengguna=None):
    utils.siapkan_folder_data()

    if id_pengguna is None:
        id_pengguna_text = input("Masukkan ID pengguna pemilik tugas: ").strip()
        if not utils.semua_angka(id_pengguna_text):
            utils.tampilan_error("ID pengguna harus berupa angka.")
            return
        id_pengguna = int(id_pengguna_text)

    daftar_tugas = ambil_data("tugas", utils.KOLOM_TUGAS)
    tugas_saya = [t for t in daftar_tugas if t["id_pemilik"] == id_pengguna]
    if len(tugas_saya) == 0:
        utils.tampilan_error("Belum ada tugas yang Anda miliki.")
        return

    print("\n=== DAFTAR TUGAS ANDA ===")
    utils.cetak_table(tugas_saya, ["id_tugas", "judul_tugas", "tenggat_waktu"])

    id_tugas_text = input("Masukkan ID tugas: ").strip()
    if not utils.semua_angka(id_tugas_text):
        utils.tampilan_error("ID tugas harus berupa angka.")
        return

    id_tugas = int(id_tugas_text)

    if not utils.apakah_pemilik_tugas(id_pengguna, id_tugas):
        utils.tampilan_error("Pengguna bukan pemilik tugas tersebut.")
        return
    
    while True:
        print("\n=== SUBTUGAS DAN PENUGASAN ===")
        print("1. Tambah subtugas")
        print("2. Lihat subtugas")
        print("3. Edit subtugas")
        print("4. Hapus subtugas")
        print("5. Tugaskan subtugas kepada anggota")
        print("0. Kembali")

        pilihan = input("Pilih menu: ").strip()
    
        if pilihan == "1":
            tambah_subtugas(id_tugas)
        elif pilihan == "2":
            tampilkan_subtugas(id_tugas)
        elif pilihan == "3":
            edit_subtugas(id_tugas)
        elif pilihan == "4":
            hapus_subtugas(id_tugas)
        elif pilihan == "5":
            penugasan_subtugas(id_tugas)
        elif pilihan == "0":
            break
        else:
            utils.tampilan_error("Menu tidak tersedia.")
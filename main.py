import utils
import login
import beranda
import label_status
import jadwal
import kolaborasi
import subtugas
import status


def menu_utama(pengguna):
    id_pengguna = pengguna["id_pengguna"]

    while True:
        print("\n=== STUDYSEAL ===")
        print("Pengguna aktif:", pengguna["nama"])

        utils.cetak_menu(
            "MENU UTAMA",
            "Beranda (Daftar Tugas)",
            "Label Status Saya",
            "Jadwal Mata Kuliah",
            "Kelola Tugas",
            "Kolaborasi & Undangan",
            "Subtugas & Penugasan",
            "Status per Anggota",
            "Logout"
        )
        pilihan = utils.input_menu_angka(8)

        if pilihan == 1:
            beranda.menu_beranda(id_pengguna)

        elif pilihan == 2:
            label_status.menu_label(id_pengguna)

        elif pilihan == 3:
            jadwal.menuJadwal(id_pengguna)

        elif pilihan == 4:
            jadwal.bukaTugas(id_pengguna)

        elif pilihan == 5:
            kolaborasi.menu_kolaborasi(pengguna)

        elif pilihan == 6:
            subtugas.main(id_pengguna)

        elif pilihan == 7:
            status.main(id_pengguna)

        else:
            login.logout()
            return


def main():
    utils.siapkan_folder_data()

    while True:
        pengguna_login = login.jalankan_login()
        if len(pengguna_login) == 0:
            print("Terima kasih telah menggunakan StudySEAL.")
            break
        menu_utama(pengguna_login)


main()
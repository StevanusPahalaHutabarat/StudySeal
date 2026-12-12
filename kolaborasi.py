daftar_pengguna = []
daftar_tugas = []
daftar_anggota_tugas = []
daftar_subtugas = []
daftar_undangan = []

def cari_data(daftar, key, nilai):
    for item in daftar:
        if item[key] == nilai:
            return item
    return None

def sudah_jadi_anggota(id_tugas, email):
    for a in daftar_anggota_tugas:
        if a["id_tugas"] == id_tugas and a["email"] == email:
            return True
    return False

def kirim_undangan(id_tugas, pengirim, email_tujuan):
    email_tujuan = email_tujuan.strip().lower()
    tugas = cari_data(daftar_tugas, "id", id_tugas)

    if not email_tujuan:
        return False, "Email tidak boleh kosong."
    if not tugas:
        return False, "Tugas tidak ditemukan."
    if tugas["pemilik"] != pengirim:
        return False, "Hanya pemilik tugas yang boleh mengundang."
    if not cari_data(daftar_pengguna, "email", email_tujuan):
        return False, "Email belum terdaftar."
    if email_tujuan == pengirim:
        return False, "Tidak bisa mengundang diri sendiri."
    if sudah_jadi_anggota(id_tugas, email_tujuan):
        return False, "Pengguna sudah menjadi anggota."

    for u in daftar_undangan:
        if u["id_tugas"] == id_tugas and u["penerima"] == email_tujuan and u["status"] == "menunggu":
            return False, "Undangan sebelumnya masih menunggu jawaban."

    daftar_undangan.append({
        "id": len(daftar_undangan) + 1,
        "id_tugas": id_tugas,
        "pengirim": pengirim,
        "penerima": email_tujuan,
        "status": "menunggu",
    })
    return True, f"Undangan ke {email_tujuan} berhasil dikirim."


def jawab_undangan(id_undangan, email_login, terima=True):
    u = cari_data(daftar_undangan, "id", id_undangan)

    if not u:
        return False, "Undangan tidak ditemukan."
    if u["penerima"] != email_login:
        return False, "Ini bukan undangan milik Anda."
    if u["status"] != "menunggu":
        return False, f"Undangan sudah {u['status']}."

    if terima:
        u["status"] = "diterima"
        daftar_anggota_tugas.append({
            "id_tugas": u["id_tugas"],
            "email": email_login,
            "peran": "anggota"
        })
        return True, "Undangan diterima."
    else:
        u["status"] = "ditolak"
        return True, "Undangan ditolak."


def daftar_anggota(id_tugas, email_login):
    if not cari_data(daftar_tugas, "id", id_tugas):
        return False, "Tugas tidak ditemukan."
    if not sudah_jadi_anggota(id_tugas, email_login):
        return False, "Anda bukan anggota tugas ini."

    hasil = [a for a in daftar_anggota_tugas if a["id_tugas"] == id_tugas]
    return True, hasil


def keluarkan_anggota(id_tugas, pelaksana, email_anggota, konfirmasi=False):
    tugas = cari_data(daftar_tugas, "id", id_tugas)

    if not tugas:
        return False, "Tugas tidak ditemukan."
    if tugas["pemilik"] != pelaksana:
        return False, "Hanya pemilik tugas yang boleh mengeluarkan anggota."
    if email_anggota == tugas["pemilik"]:
        return False, "Pemilik tugas tidak bisa dikeluarkan."
    if not sudah_jadi_anggota(id_tugas, email_anggota):
        return False, "Pengguna bukan anggota tugas ini."
    if not konfirmasi:
        return False, f"Konfirmasi diperlukan untuk mengeluarkan {email_anggota}."
    for a in daftar_anggota_tugas:
        if a["id_tugas"] == id_tugas and a["email"] == email_anggota:
            daftar_anggota_tugas.remove(a)
            break

    for s in daftar_subtugas:
        if s["id_tugas"] == id_tugas and s["ditugaskan_ke"] == email_anggota:
            s["ditugaskan_ke"] = None

    return True, f"{email_anggota} berhasil dikeluarkan."


def daftar_undangan_masuk(email_login):
    hasil = []
    for u in daftar_undangan:
        if u["penerima"] == email_login and u["status"] == "menunggu":
            tugas = cari_data(daftar_tugas, "id", u["id_tugas"])
            hasil.append({
                "id_undangan": u["id"],
                "tugas": tugas["nama"] if tugas else "(tugas dihapus)",
                "dari": u["pengirim"],})
    return hasil
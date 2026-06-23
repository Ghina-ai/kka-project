import os

daftar_tugas = []
id_tugas_terakhir = 0


def display_menu():
    print("\n===== APLIKASI TO DO LIST =====")
    print("1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Hapus Semua Tugas Selesai")
    print("6. Keluar")


def tambah_tugas():
    global id_tugas_terakhir

    judul_tugas = input("Masukkan nama tugas: ").strip()

    if judul_tugas == "":
        print("Nama tugas tidak boleh kosong!")
        return

    id_tugas_terakhir += 1
    daftar_tugas.append({
        "id":      id_tugas_terakhir,
        "judul":   judul_tugas,
        "selesai": False,
    })

    print(f"Tugas '{judul_tugas}' berhasil ditambahkan!")


def lihat_tugas():
    if len(daftar_tugas) == 0:
        print("Belum ada tugas.")
        return

    jumlah_selesai = 0
    jumlah_pending = 0

    print("\n===== DAFTAR TUGAS =====")
    for tugas in daftar_tugas:
        if tugas["selesai"]:
            status = "✓"
            jumlah_selesai += 1
        else:
            status = ""
            jumlah_pending += 1
        print(f"{tugas['id']}. {tugas['judul']} {status}")

    print(f"Selesai : {jumlah_selesai} tugas")
    print(f"di tunda : {jumlah_pending} tugas")

def tandai_tugas_selesai():
    if len(daftar_tugas) == 0:
        print("Belum ada tugas nich")
        return
    lihat_tugas()

    id_input = input("Masukkan ID tugas yang selesai: ")

    if id_input.isdigit() == False:
        print("Input harus berupa angka!")
        return

    id_input = int(id_input)
    tugas_ditemukan = False

    for tugas in daftar_tugas:
        if tugas["id"] == id_input:
            tugas_ditemukan = True
            if tugas["selesai"]:
                print(f"Tugas '{tugas['judul']}' sudah ditandai selesai.")
            else:
                tugas["selesai"] = True
                print(f"Tugas '{tugas['judul']}' ditandai selesai!")
            break

    if tugas_ditemukan == False:
        print(f"Tugas dengan ID {id_input} tidak ditemukan!")


def hapus_tugas():
    if len(daftar_tugas) == 0:
        print("Belum ada tugas.")
        return
    lihat_tugas()

    id_input = input("Masukkan ID tugas yang ingin dihapus: ")

    if id_input.isdigit() == False:
        print("Input harus berupa angka!")
        return

    id_input = int(id_input)
    tugas_ditemukan = False

    for index, tugas in enumerate(daftar_tugas):
        if tugas["id"] == id_input:
            judul_dihapus = tugas["judul"]
            daftar_tugas.pop(index)
            print(f"Tugas '{judul_dihapus}' berhasil dihapus!")
            tugas_ditemukan = True
            break

    if tugas_ditemukan == False:
        print(f"Tugas dengan ID {id_input} tidak ditemukan!")


def hapus_tugas_selesai():
    jumlah_dihapus = 0
    tugas_tersisa = []

    for tugas in daftar_tugas:
        if tugas["selesai"]:
            jumlah_dihapus += 1
        else:
            tugas_tersisa.append(tugas)

    daftar_tugas.clear()
    for tugas in tugas_tersisa:
        daftar_tugas.append(tugas)

    print(f"{jumlah_dihapus} tugas selesai berhasil dihapus!")


def main():
    while True:
        display_menu()
        pilihan = input("Pilih menu [1-6]: ")

        if pilihan == '1':
            tambah_tugas()
        elif pilihan == '2':
            lihat_tugas()
        elif pilihan == '3':
            tandai_tugas_selesai()
        elif pilihan == '4':
            hapus_tugas()
        elif pilihan == '5':
            hapus_tugas_selesai()
        elif pilihan == '6':
            print("Sampai jumpa!!")
            break
        else:
            print("Pilihan tidak valid!")

main()
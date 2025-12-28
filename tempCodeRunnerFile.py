from voting_system import VotingSystem

def main():
    sistem = VotingSystem()
    while True:
        print("""
===== 🏫 SMART CONTRACT PEMILIHAN KETUA KELAS =====
1. Login sebagai Admin
2. Masuk sebagai Pemilih
3. Keluar Program
""")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            sistem.menu_admin()
        elif pilihan == "2":
            sistem.voting()
        elif pilihan == "3":
            print("👋 Terima kasih telah menggunakan sistem pemilihan ini!")
            break
        else:
            print("⚠️ Pilihan tidak valid.\n")

if __name__ == "__main__":
    main()

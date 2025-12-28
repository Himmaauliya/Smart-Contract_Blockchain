from voting_system import VotingSystem

def main():
    sistem = VotingSystem()

    while True:
        print("""
===== 🏫 SISTEM VOTING KETUA KELAS (BLOCKCHAIN) =====
1. Tambah Kandidat
2. Voting
3. Lihat Hasil (Winner)
4. Verifikasi Blockchain (Semua Node)
5. Lihat Node Blockchain
6. Keluar
""")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            sistem.tambah_kandidat()

        elif pilihan == "2":
            sistem.voting()

        elif pilihan == "3":
            sistem.tampilkan_hasil()

        elif pilihan == "4":
            sistem.verifikasi_blockchain()

        elif pilihan == "5":
            # boleh pakai salah satu, dua-duanya ada
            sistem.tampilkan_node_blockchain()
            # atau: sistem.tampilkan_blockchain()

        elif pilihan == "6":
            print("👋 Program selesai.")
            break

        else:
            print("⚠️ Pilihan tidak valid.\n")

if __name__ == "__main__":
    main()

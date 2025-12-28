import time
from distributed_network import DistributedNetwork

class VotingSystem:
    def __init__(self):
        # jaringan terdistribusi (misal 3 node)
        self.network = DistributedNetwork(jumlah_node=3)

        self.kandidat = []
        self.pemilih = {}

    # ================== KANDIDAT ==================
    def tambah_kandidat(self):
        nama = input("Masukkan nama kandidat: ").strip()
        if not nama:
            print("⚠️ Nama kandidat tidak boleh kosong.\n")
        elif nama in self.kandidat:
            print("⚠️ Kandidat sudah ada.\n")
        else:
            self.kandidat.append(nama)
            print(f"✅ Kandidat '{nama}' berhasil ditambahkan!\n")

    def tampilkan_kandidat(self):
        print("\n=== 🗳️ DAFTAR KANDIDAT ===")
        for i, k in enumerate(self.kandidat, 1):
            print(f"{i}. {k}")
        print("===========================\n")

    # ================== VOTING ==================
    def voting(self):
        if not self.kandidat:
            print("⚠️ Belum ada kandidat. Tambahkan kandidat dulu.\n")
            return

        nama = input("Masukkan nama pemilih: ").strip()
        if nama in self.pemilih:
            print("❌ Anda sudah voting.\n")
            return

        self.tampilkan_kandidat()

        try:
            pilihan = int(input("Pilih kandidat (nomor): "))
            if 1 <= pilihan <= len(self.kandidat):
                kandidat_terpilih = self.kandidat[pilihan - 1]

                # simpan lokal (buat hitung hasil)
                self.pemilih[nama] = kandidat_terpilih

                # DISTRIBUTED (PARALEL)
                print("\n📡 Broadcasting vote ke semua node...")
                self.network.broadcast_vote(nama, kandidat_terpilih)

                print("✅ Suara berhasil dicatat di seluruh node!\n")
            else:
                print("⚠️ Pilihan tidak valid.\n")
        except ValueError:
            print("⚠️ Masukkan nomor yang benar.\n")

    # ================== HASIL + WINNER ==================
    def tampilkan_hasil(self):
        print("\n📊 === HASIL PEMILIHAN ===")

        if not self.pemilih:
            print("⚠️ Belum ada suara masuk.\n")
            return

        hasil = {k: 0 for k in self.kandidat}
        for k in self.pemilih.values():
            hasil[k] += 1

        for k, v in hasil.items():
            print(f"- {k}: {v} suara")

        suara_tertinggi = max(hasil.values())
        pemenang = [k for k, v in hasil.items() if v == suara_tertinggi]

        print("\n🏆 === PEMENANG ===")
        if len(pemenang) == 1:
            print(f"{pemenang[0]} dengan {suara_tertinggi} suara 🎉")
        else:
            print("Seri antara:")
            for p in pemenang:
                print(f"- {p} ({suara_tertinggi} suara)")

        print("==========================\n")

    # ================== VERIFIKASI ==================
    def verifikasi_blockchain(self):
        print("\n🔍 Verifikasi Blockchain di Semua Node")
        self.network.verifikasi_semua_node()
        print()

    # ================== NODE BLOCKCHAIN ==================
    def tampilkan_node_blockchain(self):
        print("\n🔗 === STRUKTUR BLOCKCHAIN PER NODE ===\n")

        for node in self.network.nodes:
            print(f"🌐 NODE {node.node_id}")
            chain = node.blockchain.chain

            for i, block in enumerate(chain):
                print(f"🧱 Block #{block.index}")
                print(f"Waktu      : {block.timestamp}")

                if i == 0:
                    print("Tipe       : Genesis Block")
                    print(f"Prev Hash  : {block.previous_hash}")
                else:
                    prev_time = time.strptime(chain[i-1].timestamp)
                    curr_time = time.strptime(block.timestamp)
                    selisih = int(time.mktime(curr_time) - time.mktime(prev_time))

                    print(f"Terbentuk  : +{selisih} detik")
                    print(f"Voter      : {block.voter}")
                    print(f"Candidate  : {block.candidate}")
                    print(f"Prev Hash  : {block.previous_hash[:12]}...")

                print(f"Hash       : {block.hash[:12]}...")
                print("-" * 45)

            print("=" * 50)

    # ===== ALIAS BIAR TIDAK ERROR JIKA DIPANGGIL NAMA LAMA =====
    def tampilkan_blockchain(self):
        self.tampilkan_node_blockchain()

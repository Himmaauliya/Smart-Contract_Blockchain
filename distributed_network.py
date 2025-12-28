import threading
from blockchain import Blockchain

class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.blockchain = Blockchain()

    def receive_block(self, voter, candidate):
        self.blockchain.add_block(voter, candidate)
        print(f"🌐 Node {self.node_id} menerima block")

class DistributedNetwork:
    def __init__(self, jumlah_node=3):
        self.nodes = [Node(i + 1) for i in range(jumlah_node)]

    def broadcast_vote(self, voter, candidate):
        threads = []

        for node in self.nodes:
            t = threading.Thread(
                target=node.receive_block,
                args=(voter, candidate)
            )
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

    def verifikasi_semua_node(self):
        for node in self.nodes:
            status = "VALID" if node.blockchain.is_valid() else "TIDAK VALID"
            print(f"Node {node.node_id}: {status}")

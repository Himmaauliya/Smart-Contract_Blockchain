import hashlib
import time

class Block:
    def __init__(self, index, timestamp, voter, candidate, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.voter = voter
        self.candidate = candidate
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = f"{self.index}{self.timestamp}{self.voter}{self.candidate}{self.previous_hash}"
        return hashlib.sha256(data.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, time.ctime(), "Genesis", "None", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, voter, candidate):
        latest = self.get_latest_block()
        new_block = Block(
            len(self.chain),
            time.ctime(),
            voter,
            candidate,
            latest.hash
        )
        self.chain.append(new_block)

    def is_valid(self):
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]

            if curr.hash != curr.calculate_hash():
                return False
            if curr.previous_hash != prev.hash:
                return False
        return True

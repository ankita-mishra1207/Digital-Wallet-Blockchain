import hashlib
import json
from datetime import datetime


class Block:
    def __init__(
        self,
        index,
        transactions,
        previous_hash,
        nonce=0,
        timestamp=None,
        current_hash=None
    ):
        self.index = index
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce

        if timestamp:
            self.timestamp = timestamp
        else:
            self.timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        if current_hash:
            self.hash = current_hash
        else:
            self.hash = self.calculate_hash()

    def calculate_hash(self):

        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }

        block_string = json.dumps(
            block_data,
            sort_keys=True
        ).encode()

        return hashlib.sha256(block_string).hexdigest()

    def mine(self, difficulty):

        target = "0" * difficulty

        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

    def to_dict(self):

        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            index=data["index"],
            transactions=data["transactions"],
            previous_hash=data["previous_hash"],
            nonce=data["nonce"],
            timestamp=data["timestamp"],
            current_hash=data["hash"]
        )

    def __str__(self):

        return (
            f"\n{'='*70}\n"
            f"Block #{self.index}\n"
            f"{'='*70}\n"
            f"Timestamp      : {self.timestamp}\n"
            f"Previous Hash  : {self.previous_hash}\n"
            f"Current Hash   : {self.hash}\n"
            f"Nonce          : {self.nonce}\n"
            f"Transactions   : {len(self.transactions)}\n"
        )
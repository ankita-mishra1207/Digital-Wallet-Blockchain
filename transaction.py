import hashlib
import json
from datetime import datetime


class Transaction:

    def __init__(
        self,
        sender,
        receiver,
        amount,
        timestamp=None,
        tx_id=None
    ):

        self.sender = sender
        self.receiver = receiver
        self.amount = amount

        if timestamp:
            self.timestamp = timestamp
        else:
            self.timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        if tx_id:
            self.tx_id = tx_id
        else:
            self.tx_id = self.generate_tx_id()

    def generate_tx_id(self):

        data = {
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "timestamp": self.timestamp
        }

        encoded = json.dumps(
            data,
            sort_keys=True
        ).encode()

        return hashlib.sha256(encoded).hexdigest()

    def to_dict(self):

        return {
            "tx_id": self.tx_id,
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            sender=data["sender"],
            receiver=data["receiver"],
            amount=data["amount"],
            timestamp=data["timestamp"],
            tx_id=data["tx_id"]
        )

    def __str__(self):

        return (
            f"Transaction ID : {self.tx_id}\n"
            f"Sender         : {self.sender}\n"
            f"Receiver       : {self.receiver}\n"
            f"Amount         : {self.amount} Coins\n"
            f"Timestamp      : {self.timestamp}"
        )
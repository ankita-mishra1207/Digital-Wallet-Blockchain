import hashlib
import secrets
from transaction import Transaction


class Wallet:

    def __init__(
        self,
        owner,
        address=None,
        private_key=None,
        public_key=None
    ):

        self.owner = owner

        if private_key:
            self.private_key = private_key
        else:
            self.private_key = secrets.token_hex(32)

        if public_key:
            self.public_key = public_key
        else:
            self.public_key = hashlib.sha256(
                self.private_key.encode()
            ).hexdigest()

        if address:
            self.address = address
        else:
            self.address = hashlib.sha256(
                self.public_key.encode()
            ).hexdigest()[:40]

    # ----------------------------------------

    def create_transaction(
        self,
        receiver_address,
        amount
    ):

        transaction = Transaction(
            sender=self.address,
            receiver=receiver_address,
            amount=amount
        )

        return transaction

    # ----------------------------------------

    def get_address(self):

        return self.address

    # ----------------------------------------

    def get_public_key(self):

        return self.public_key

    # ----------------------------------------

    def get_private_key(self):

        return self.private_key

    # ----------------------------------------

    def to_dict(self):

        return {
            "owner": self.owner,
            "address": self.address,
            "private_key": self.private_key,
            "public_key": self.public_key
        }

    # ----------------------------------------

    @classmethod
    def from_dict(cls, data):

        return cls(
            owner=data["owner"],
            address=data["address"],
            private_key=data["private_key"],
            public_key=data["public_key"]
        )

    # ----------------------------------------

    def __str__(self):

        return (
            f"\n{'='*60}\n"
            f"Owner        : {self.owner}\n"
            f"Address      : {self.address}\n"
            f"Public Key   : {self.public_key[:32]}...\n"
            f"{'='*60}\n"
        )
import json
import os

from blockchain import Blockchain
from wallet import Wallet


class Storage:

    def __init__(
        self,
        blockchain_file="blockchain.json",
        wallet_file="wallets.json"
    ):

        self.blockchain_file = blockchain_file
        self.wallet_file = wallet_file

    # ----------------------------------------------------

    def save_blockchain(self, blockchain):

        with open(self.blockchain_file, "w") as file:

            json.dump(
                blockchain.to_dict(),
                file,
                indent=4
            )

    # ----------------------------------------------------

    def load_blockchain(self):

        if not os.path.exists(self.blockchain_file):

            return Blockchain()

        try:

            with open(self.blockchain_file, "r") as file:

                data = json.load(file)

            return Blockchain.from_dict(data)

        except Exception:

            return Blockchain()

    # ----------------------------------------------------

    def save_wallets(self, wallets):

        data = {}

        for address, wallet in wallets.items():

            data[address] = wallet.to_dict()

        with open(self.wallet_file, "w") as file:

            json.dump(
                data,
                file,
                indent=4
            )

    # ----------------------------------------------------

    def load_wallets(self):

        wallets = {}

        if not os.path.exists(self.wallet_file):

            return wallets

        try:

            with open(self.wallet_file, "r") as file:

                data = json.load(file)

            for address, wallet_data in data.items():

                wallets[address] = Wallet.from_dict(wallet_data)

        except Exception:

            pass

        return wallets

    # ----------------------------------------------------

    def save_all(self, blockchain, wallets):

        self.save_blockchain(blockchain)

        self.save_wallets(wallets)

    # ----------------------------------------------------

    def load_all(self):

        blockchain = self.load_blockchain()

        wallets = self.load_wallets()

        return blockchain, wallets

    # ----------------------------------------------------

    def blockchain_exists(self):

        return os.path.exists(self.blockchain_file)

    # ----------------------------------------------------

    def wallets_exist(self):

        return os.path.exists(self.wallet_file)

    # ----------------------------------------------------

    def reset(self):

        if os.path.exists(self.blockchain_file):

            os.remove(self.blockchain_file)

        if os.path.exists(self.wallet_file):

            os.remove(self.wallet_file)
from block import Block
from transaction import Transaction


class Blockchain:

    def __init__(self, difficulty=4, mining_reward=50):

        self.chain = []
        self.pending_transactions = []
        self.difficulty = difficulty
        self.mining_reward = mining_reward

        self.create_genesis_block()

    # -------------------------------------------------

    def create_genesis_block(self):

        genesis = Block(
            index=0,
            transactions=[],
            previous_hash="0"
        )

        genesis.mine(self.difficulty)

        self.chain.append(genesis)

    # -------------------------------------------------

    def get_latest_block(self):

        return self.chain[-1]

    # -------------------------------------------------

    def add_transaction(self, transaction):

        if not isinstance(transaction, Transaction):
            raise TypeError("Transaction must be a Transaction object.")

        self.pending_transactions.append(transaction)

    # -------------------------------------------------

    def mine_pending_transactions(self, miner_address):

        reward = Transaction(
            sender="SYSTEM",
            receiver=miner_address,
            amount=self.mining_reward
        )

        self.pending_transactions.append(reward)

        block = Block(
            index=len(self.chain),
            transactions=[
                tx.to_dict()
                for tx in self.pending_transactions
            ],
            previous_hash=self.get_latest_block().hash
        )

        block.mine(self.difficulty)

        self.chain.append(block)

        self.pending_transactions.clear()

    # -------------------------------------------------

    def calculate_balance(self, wallet_address):

        balance = 100

        for block in self.chain:

            for tx in block.transactions:

                if tx["sender"] == wallet_address:
                    balance -= tx["amount"]

                if tx["receiver"] == wallet_address:
                    balance += tx["amount"]

        return balance

    # -------------------------------------------------

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True

    # -------------------------------------------------

    def get_all_transactions(self):

        transactions = []

        for block in self.chain:

            for tx in block.transactions:

                transactions.append(tx)

        return transactions

    # -------------------------------------------------

    def to_dict(self):

        return [
            block.to_dict()
            for block in self.chain
        ]

    # -------------------------------------------------

    @classmethod
    def from_dict(cls, data):

        blockchain = cls()

        blockchain.chain = [
            Block.from_dict(block)
            for block in data
        ]

        return blockchain

    # -------------------------------------------------

    def __str__(self):

        return (
            f"Blockchain\n"
            f"Blocks               : {len(self.chain)}\n"
            f"Pending Transactions : {len(self.pending_transactions)}\n"
            f"Difficulty           : {self.difficulty}\n"
            f"Mining Reward        : {self.mining_reward} Coins"
        )
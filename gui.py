import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from wallet import Wallet
from blockchain import Blockchain
from storage import Storage
from utils import *


class BlockchainWalletGUI:

    def __init__(self):

        self.storage = Storage()

        self.blockchain, self.wallets = self.storage.load_all()

        self.current_wallet = None

        self.root = tk.Tk()

        self.root.title("Blockchain Digital Wallet")

        self.root.geometry("900x650")

        self.root.resizable(False, False)

        center_window(self.root, 900, 650)

        self.main_frame = tk.Frame(self.root)

        self.main_frame.pack(fill="both", expand=True)

        self.show_home()

        self.root.mainloop()

    # ---------------------------------------------------

    def show_home(self):

        clear_frame(self.main_frame)

        create_title(
            self.main_frame,
            "BLOCKCHAIN DIGITAL WALLET"
        )

        separator(self.main_frame)

        create_button(
            self.main_frame,
            "Create Wallet",
            self.create_wallet_screen
        )

        create_button(
            self.main_frame,
            "Login",
            self.login_screen
        )

        create_button(
            self.main_frame,
            "Exit",
            self.root.destroy
        )

    # ---------------------------------------------------

    def create_wallet_screen(self):

        clear_frame(self.main_frame)

        create_title(
            self.main_frame,
            "Create Wallet"
        )

        create_label(
            self.main_frame,
            "Owner Name"
        )

        owner_entry = create_entry(
            self.main_frame
        )

        def create_wallet():

            owner = owner_entry.get().strip()

            if owner == "":

                show_error(
                    "Error",
                    "Owner name required."
                )

                return

            wallet = Wallet(owner)

            self.wallets[
                wallet.address
            ] = wallet

            self.storage.save_wallets(
                self.wallets
            )

            show_info(
                "Success",
                "Wallet Created Successfully!"
            )

            self.current_wallet = wallet

            self.dashboard()

        create_button(
            self.main_frame,
            "Create",
            create_wallet
        )

        create_button(
            self.main_frame,
            "Back",
            self.show_home
        )

    # ---------------------------------------------------

    def login_screen(self):

        clear_frame(self.main_frame)

        create_title(
            self.main_frame,
            "Login"
        )

        create_label(
            self.main_frame,
            "Wallet Address"
        )

        address_entry = create_entry(
            self.main_frame
        )

        def login():

            address = address_entry.get().strip()

            if address in self.wallets:

                self.current_wallet = self.wallets[
                    address
                ]

                self.dashboard()

            else:

                show_error(
                    "Login Failed",
                    "Wallet Not Found"
                )

        create_button(
            self.main_frame,
            "Login",
            login
        )

        create_button(
            self.main_frame,
            "Back",
            self.show_home
        )

    # ---------------------------------------------------

    def dashboard(self):

        clear_frame(self.main_frame)

        balance = self.blockchain.calculate_balance(
            self.current_wallet.address
        )

        create_title(
            self.main_frame,
            "Dashboard"
        )

        separator(
            self.main_frame
        )

        create_label(
            self.main_frame,
            f"Owner : {self.current_wallet.owner}"
        )

        create_label(
            self.main_frame,
            f"Address : {self.current_wallet.address}"
        )

        create_label(
            self.main_frame,
            f"Balance : {balance} Coins"
        )

        separator(
            self.main_frame
        )

        create_button(
            self.main_frame,
            "Send Coins",
            self.send_screen
        )

        create_button(
            self.main_frame,
            "Mine Block",
            self.mine_block
        )

        create_button(
            self.main_frame,
            "Transaction History",
            self.history_screen
        )

        create_button(
            self.main_frame,
            "View Blockchain",
            self.blockchain_screen
        )

        create_button(
            self.main_frame,
            "Logout",
            self.logout
        )
            # ---------------------------------------------------

    def send_screen(self):

        clear_frame(self.main_frame)

        create_title(
            self.main_frame,
            "Send Coins"
        )

        create_label(
            self.main_frame,
            "Receiver Wallet Address"
        )

        receiver_entry = create_entry(
            self.main_frame
        )

        create_label(
            self.main_frame,
            "Amount"
        )

        amount_entry = create_entry(
            self.main_frame
        )

        def send():

            receiver = receiver_entry.get().strip()

            amount_text = amount_entry.get().strip()

            if receiver not in self.wallets:

                show_error(
                    "Error",
                    "Receiver Wallet Not Found."
                )

                return

            try:

                amount = float(amount_text)

            except ValueError:

                show_error(
                    "Error",
                    "Invalid Amount."
                )

                return

            balance = self.blockchain.calculate_balance(
                self.current_wallet.address
            )

            if amount <= 0:

                show_error(
                    "Error",
                    "Amount must be greater than zero."
                )

                return

            if amount > balance:

                show_error(
                    "Error",
                    "Insufficient Balance."
                )

                return

            transaction = self.current_wallet.create_transaction(
                receiver,
                amount
            )

            self.blockchain.add_transaction(
                transaction
            )

            self.storage.save_all(
                self.blockchain,
                self.wallets
            )

            show_info(
                "Success",
                "Transaction Added.\nMine a block to confirm it."
            )

            self.dashboard()

        create_button(
            self.main_frame,
            "Send",
            send
        )

        create_button(
            self.main_frame,
            "Back",
            self.dashboard
        )

    # ---------------------------------------------------

    def mine_block(self):

        self.blockchain.mine_pending_transactions(
            self.current_wallet.address
        )

        self.storage.save_all(
            self.blockchain,
            self.wallets
        )

        show_info(
            "Mining",
            "Block Mined Successfully!"
        )

        self.dashboard()

    # ---------------------------------------------------

    def history_screen(self):

        clear_frame(
            self.main_frame
        )

        create_title(
            self.main_frame,
            "Transaction History"
        )

        columns = (
            "Sender",
            "Receiver",
            "Amount",
            "Time"
        )

        table = create_table(
            self.main_frame,
            columns
        )

        table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        address = self.current_wallet.address

        for tx in self.blockchain.get_all_transactions():

            if (
                tx["sender"] == address
                or
                tx["receiver"] == address
            ):

                table.insert(
                    "",
                    "end",
                    values=(
                        shorten_hash(tx["sender"]),
                        shorten_hash(tx["receiver"]),
                        tx["amount"],
                        tx["timestamp"]
                    )
                )

        create_button(
            self.main_frame,
            "Back",
            self.dashboard
        )

    # ---------------------------------------------------

    def blockchain_screen(self):

        clear_frame(
            self.main_frame
        )

        create_title(
            self.main_frame,
            "Blockchain Explorer"
        )

        text = tk.Text(
            self.main_frame,
            width=100,
            height=25,
            font=("Consolas", 10)
        )

        scrollbar = tk.Scrollbar(
            self.main_frame,
            command=text.yview
        )

        text.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        text.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        for block in self.blockchain.chain:

            text.insert(
                tk.END,
                f"\n{'='*70}\n"
            )

            text.insert(
                tk.END,
                f"Block #{block.index}\n\n"
            )

            text.insert(
                tk.END,
                f"Timestamp : {block.timestamp}\n\n"
            )

            text.insert(
                tk.END,
                f"Previous Hash :\n{block.previous_hash}\n\n"
            )

            text.insert(
                tk.END,
                f"Hash :\n{block.hash}\n\n"
            )

            text.insert(
                tk.END,
                f"Nonce : {block.nonce}\n\n"
            )

            text.insert(
                tk.END,
                "Transactions\n"
            )

            text.insert(
                tk.END,
                "-" * 60 + "\n"
            )

            if len(block.transactions) == 0:

                text.insert(
                    tk.END,
                    "No Transactions\n\n"
                )

            else:

                for tx in block.transactions:

                    text.insert(
                        tk.END,
                        f"Sender   : {tx['sender']}\n"
                    )

                    text.insert(
                        tk.END,
                        f"Receiver : {tx['receiver']}\n"
                    )

                    text.insert(
                        tk.END,
                        f"Amount   : {tx['amount']} Coins\n"
                    )

                    text.insert(
                        tk.END,
                        f"Time     : {tx['timestamp']}\n"
                    )

                    text.insert(
                        tk.END,
                        "-" * 40 + "\n"
                    )

        text.configure(
            state="disabled"
        )

        create_button(
            self.main_frame,
            "Back",
            self.dashboard
        )

    # ---------------------------------------------------

    def logout(self):

        self.current_wallet = None

        self.storage.save_all(
            self.blockchain,
            self.wallets
        )

        self.show_home()
            # ---------------------------------------------------

    def refresh_dashboard(self):

        self.dashboard()

    # ---------------------------------------------------

    def save_data(self):

        self.storage.save_all(
            self.blockchain,
            self.wallets
        )

        show_info(
            "Saved",
            "Wallet and Blockchain saved successfully."
        )

    # ---------------------------------------------------

    def validate_blockchain(self):

        if self.blockchain.is_chain_valid():

            show_info(
                "Blockchain Status",
                "Blockchain is VALID."
            )

        else:

            show_error(
                "Blockchain Status",
                "Blockchain has been tampered with!"
            )

    # ---------------------------------------------------

    def on_close(self):

        self.storage.save_all(
            self.blockchain,
            self.wallets
        )

        self.root.destroy()


# -------------------------------------------------------

if __name__ == "__main__":

    app = BlockchainWalletGUI()

    app.root.protocol(
        "WM_DELETE_WINDOW",
        app.on_close
    )
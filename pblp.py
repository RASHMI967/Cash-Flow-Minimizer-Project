import tkinter as tk
from tkinter import messagebox

class CashFlowMinimizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cash Flow Minimizer")
        self.root.geometry("600x400")
        self.transactions = []

        self.setup_ui()

    def setup_ui(self):
        # Labels
        tk.Label(self.root, text="Sender", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=10)
        tk.Label(self.root, text="Receiver", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=10, pady=10)
        tk.Label(self.root, text="Amount (₹)", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=10, pady=10)

        # Entry fields
        self.sender_entry = tk.Entry(self.root)
        self.receiver_entry = tk.Entry(self.root)
        self.amount_entry = tk.Entry(self.root)

        self.sender_entry.grid(row=1, column=0, padx=10)
        self.receiver_entry.grid(row=1, column=1, padx=10)
        self.amount_entry.grid(row=1, column=2, padx=10)

        # Buttons
        tk.Button(self.root, text="Add Transaction", command=self.add_transaction, bg="lightgreen").grid(row=1, column=3, padx=10)
        tk.Button(self.root, text="Minimize Cash Flow", command=self.minimize_cash_flow, bg="lightblue").grid(row=2, column=1, columnspan=2, pady=10)

        # Result Text Box
        self.result_text = tk.Text(self.root, height=15, width=70, bg="#f0f0f0")
        self.result_text.grid(row=3, column=0, columnspan=4, padx=10, pady=10)

    def add_transaction(self):
        sender = self.sender_entry.get().strip()
        receiver = self.receiver_entry.get().strip()
        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid amount.")
            return

        if not sender or not receiver:
            messagebox.showerror("Invalid Input", "Sender and Receiver names cannot be empty.")
            return

        if sender == receiver:
            messagebox.showerror("Invalid Input", "Sender and Receiver cannot be the same.")
            return

        self.transactions.append((sender, receiver, amount))
        self.result_text.insert(tk.END, f"Added: {sender} pays {receiver} ₹{amount:.2f}\n")
        self.sender_entry.delete(0, tk.END)
        self.receiver_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

    def get_net_balances(self):
        balance = {}
        for sender, receiver, amount in self.transactions:
            balance[sender] = balance.get(sender, 0) - amount
            balance[receiver] = balance.get(receiver, 0) + amount
        return balance

    def minimize_cash_flow(self):
        balance = self.get_net_balances()
        debtors = []
        creditors = []

        for person, amount in balance.items():
            if round(amount, 2) < 0:
                debtors.append((person, -round(amount, 2)))
            elif round(amount, 2) > 0:
                creditors.append((person, round(amount, 2)))

        debtors.sort(key=lambda x: x[1], reverse=True)
        creditors.sort(key=lambda x: x[1], reverse=True)

        i = j = 0
        result = []

        while i < len(debtors) and j < len(creditors):
            debtor, d_amt = debtors[i]
            creditor, c_amt = creditors[j]

            settled_amt = min(d_amt, c_amt)
            result.append(f"{debtor} pays {creditor} ₹{settled_amt:.2f}")

            d_amt -= settled_amt
            c_amt -= settled_amt

            if d_amt == 0:
                i += 1
            else:
                debtors[i] = (debtor, d_amt)

            if c_amt == 0:
                j += 1
            else:
                creditors[j] = (creditor, c_amt)

        self.result_text.insert(tk.END, "\n--- Suggested Settlements ---\n")
        for line in result:
            self.result_text.insert(tk.END, line + "\n")

        if not result:
            self.result_text.insert(tk.END, "All accounts are already settled!\n")

# Run the App
if __name__ == "__main__":
    root = tk.Tk()
    app = CashFlowMinimizerApp(root)
    root.mainloop()

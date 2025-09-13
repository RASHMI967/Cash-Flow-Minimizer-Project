
import tkinter as tk
import sqlite3

# SQLite database setup
conn = sqlite3.connect('transactions.db')
c = conn.cursor()
c.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT,
        receiver TEXT,
        amount REAL
    )
''')
conn.commit()

# Core Logic: Greedy Algorithm to minimize cash flow
def minCashFlow(amount, text_widget):
    def get_max_index(arr):
        return arr.index(max(arr))

    def get_min_index(arr):
        return arr.index(min(arr))

    def min_of_2(x, y):
        return x if x < y else y

    def settle_debt(amount):
        max_credit = get_max_index(amount)
        max_debit = get_min_index(amount)

        if amount[max_credit] == 0 and amount[max_debit] == 0:
            return

        min_amount = min_of_2(-amount[max_debit], amount[max_credit])
        amount[max_credit] -= min_amount
        amount[max_debit] += min_amount

        sender = f"Person {max_debit}"
        receiver = f"Person {max_credit}"
        text_widget.insert(tk.END, f"{sender} pays {min_amount:.2f} to {receiver}\n")

        # Insert into database
        c.execute("INSERT INTO transactions (sender, receiver, amount) VALUES (?, ?, ?)", (sender, receiver, min_amount))
        conn.commit()

        settle_debt(amount)

    settle_debt(amount)

# Tkinter GUI
def calculate():
    try:
        n = int(entry_people.get())
        amount = [0] * n

        input_data = entry_amounts.get("1.0", tk.END).strip().split('\n')
        for data in input_data:
            if data.strip() == "":
                continue
            giver, taker, amt = map(str.strip, data.split(','))
            giver, taker, amt = int(giver), int(taker), float(amt)
            amount[giver] -= amt
            amount[taker] += amt

        output.delete("1.0", tk.END)
        minCashFlow(amount, output)
    except Exception as e:
        output.insert(tk.END, f"Error: {e}\n")

# GUI setup
root = tk.Tk()
root.title("Cash Flow Minimizer with DB")

tk.Label(root, text="Enter number of people:").pack()
entry_people = tk.Entry(root)
entry_people.pack()

tk.Label(root, text="Enter transactions (giver,taker,amount):").pack()
entry_amounts = tk.Text(root, height=5, width=50)
entry_amounts.pack()

tk.Button(root, text="Calculate", command=calculate).pack()

tk.Label(root, text="Optimized Transactions:").pack()
output = tk.Text(root, height=10, width=50)
output.pack()

root.mainloop()

# Close connection when program exits
conn.close()

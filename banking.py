from database import connect_db

def create_account():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))
    name = input("Enter name: ")
    balance = float(input("Enter balance: "))

    if balance < 0:
        print("Invalid balance!\n")
        return

    cursor.execute("SELECT * FROM accounts WHERE acc_no=?", (acc_no,))
    if cursor.fetchone():
        print("Account already exists!\n")
    else:
        cursor.execute("INSERT INTO accounts VALUES (?, ?, ?)", (acc_no, name, balance))
        conn.commit()
        print("Account created!\n")

    conn.close()


def deposit():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))
    amount = float(input("Enter amount: "))

    if amount <= 0:
        print("Invalid amount!\n")
        return

    cursor.execute("SELECT balance FROM accounts WHERE acc_no=?", (acc_no,))
    result = cursor.fetchone()

    if result:
        new_balance = result[0] + amount
        cursor.execute("UPDATE accounts SET balance=? WHERE acc_no=?", (new_balance, acc_no))
        cursor.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?, 'Deposit', ?)", (acc_no, amount))
        conn.commit()
        print("Money deposited!\n")
    else:
        print("Account not found!\n")

    conn.close()


def withdraw():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))
    amount = float(input("Enter amount: "))

    cursor.execute("SELECT balance FROM accounts WHERE acc_no=?", (acc_no,))
    result = cursor.fetchone()

    if result:
        if amount <= 0:
            print("Invalid amount!\n")
        elif result[0] < amount:
            print("Not enough balance!\n")
        else:
            new_balance = result[0] - amount
            cursor.execute("UPDATE accounts SET balance=? WHERE acc_no=?", (new_balance, acc_no))
            cursor.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (?, 'Withdraw', ?)", (acc_no, amount))
            conn.commit()
            print("Money withdrawn!\n")
    else:
        print("Account not found!\n")

    conn.close()


def check_balance():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))

    cursor.execute("SELECT name, balance FROM accounts WHERE acc_no=?", (acc_no,))
    result = cursor.fetchone()

    if result:
        print("Name:", result[0])
        print("Balance:", result[1], "\n")
    else:
        print("Account not found!\n")

    conn.close()


def search_account():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))

    cursor.execute("SELECT * FROM accounts WHERE acc_no=?", (acc_no,))
    result = cursor.fetchone()

    if result:
        print(result, "\n")
    else:
        print("Account not found!\n")

    conn.close()


def delete_account():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))

    cursor.execute("SELECT * FROM accounts WHERE acc_no=?", (acc_no,))
    if cursor.fetchone():
        cursor.execute("DELETE FROM accounts WHERE acc_no=?", (acc_no,))
        conn.commit()
        print("Account deleted!\n")
    else:
        print("Account not found!\n")

    conn.close()


def transaction_history():
    conn = connect_db()
    cursor = conn.cursor()

    acc_no = int(input("Enter account number: "))

    cursor.execute("SELECT type, amount FROM transactions WHERE acc_no=?", (acc_no,))
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    if not rows:
        print("No transactions found!\n")

    conn.close()

import sqlite3
import hashlib
import secrets
import hmac


# 1. Create the database and tables

def create_database():

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL
            )
        """)

        # Create expenses table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                user_id INTEGER REFERENCES users(id)
            )
        """)

        # Check whether user_id already exists
        cursor.execute("PRAGMA table_info(expenses)")
        columns = [column[1] for column in cursor.fetchall()]

        # Add user_id to an older database if necessary
        if "user_id" not in columns:
            cursor.execute("""
                ALTER TABLE expenses
                ADD COLUMN user_id INTEGER REFERENCES users(id)
            """)

        connection.commit()

    finally:
        connection.close()



# 2. Hash a password
def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return password_hash.hex(), salt.hex()


# 3. Verify a password
def verify_password(password, stored_hash, stored_salt):

    salt = bytes.fromhex(stored_salt)

    password_hash, _ = hash_password(password, salt)

    return hmac.compare_digest(
        password_hash,
        stored_hash
    )


# 4. Register a new user
def register_user(username, password):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        # Generate password hash and salt
        password_hash, salt = hash_password(password)

        cursor.execute("""
            INSERT INTO users (username, password_hash, salt)
            VALUES (?, ?, ?)
        """, (username.strip(), password_hash, salt))

        connection.commit()

        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "Username already exists. Try another one."

    finally:
        connection.close()



# 9. Login an existing user
def login_user(username, password):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, username, password_hash, salt
            FROM users
            WHERE username = ? COLLATE NOCASE
        """, (username.strip(),))

        user = cursor.fetchone()

        if user is None:
            return False, None, "Username does not exist."

        user_id, stored_username, stored_hash, stored_salt = user

        if verify_password(password, stored_hash, stored_salt):

            return True, user_id, "Login successful!"

        else:
            return False, None, "Incorrect password."

    finally:
        connection.close()



def add_expense(user_id, name, amount, category, date):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO expenses
            (user_id, name, amount, category, date)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, name, amount, category, date))

        connection.commit()

    finally:
        connection.close()




def get_expenses(user_id):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, name, amount, category, date
            FROM expenses
            WHERE user_id = ?
            ORDER BY date DESC
        """, (user_id,))

        expenses = cursor.fetchall()

        return expenses

    finally:
        connection.close()



# 6. Update an existing expense

def update_expense(user_id, expense_id, name, amount, category, date):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE expenses
            SET name = ?, amount = ?, category = ?, date = ?
            WHERE id = ? AND user_id = ?
        """, (name, amount, category, date, expense_id, user_id))

        connection.commit()

    finally:
        connection.close()



# 7. Delete an expense

def delete_expense(user_id, expense_id):

    connection = sqlite3.connect("expenses.db")

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM expenses
            WHERE id = ? AND user_id = ?
        """, (expense_id, user_id))

        connection.commit()

    finally:
        connection.close()



# 8. Create the database when this module is run
if __name__ == "__main__":
    create_database()
    print("Database and tables created successfully!")

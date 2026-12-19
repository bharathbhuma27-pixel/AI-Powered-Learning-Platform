
import sqlite3
import hashlib
import secrets
from datetime import datetime


DB_NAME = "eduai.db"


# DATABASE CONNECTION
def get_connection():
    return sqlite3.connect(
        DB_NAME,
        check_same_thread=False
    )


# INITIALIZE DATABASE
def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            course TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            UNIQUE(email, course)
        )
    """)

    conn.commit()
    conn.close()


# PASSWORD HASHING
def hash_password(password, salt=None):

    salt = salt or secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()

    return f"{salt}${hashed}"


# VERIFY PASSWORD
def verify_password(password, stored_password):

    try:

        salt, original_hash = stored_password.split("$")

        new_hash = hash_password(
            password,
            salt
        ).split("$")[1]

        return secrets.compare_digest(
            new_hash,
            original_hash
        )

    except (ValueError, AttributeError):
        return False


# REGISTER STUDENT
def register_user(name, email, password):

    conn = get_connection()

    try:

        conn.execute(
            """
            INSERT INTO users
            (name, email, password, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                name.strip(),
                email.strip().lower(),
                hash_password(password),
                datetime.now().strftime("%Y-%m-%d")
            )
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# LOGIN STUDENT
def login_user(email, password):

    conn = get_connection()

    user = conn.execute(
        """
        SELECT name, email, password
        FROM users
        WHERE email = ?
        """,
        (email.strip().lower(),)
    ).fetchone()

    conn.close()

    if user and verify_password(password, user[2]):

        return {
            "name": user[0],
            "email": user[1]
        }

    return None


# GET REGISTERED STUDENT COUNT
def get_user_count():

    conn = get_connection()

    count = conn.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    conn.close()

    return count

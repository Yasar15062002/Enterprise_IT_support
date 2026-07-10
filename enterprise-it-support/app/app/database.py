import sqlite3

DB = "data/support.db"

def get_connection():
    return sqlite3.connect(DB)
import sqlite3

DB_NAME = "planning.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():

    conn = connect()
    cur = conn.cursor()

    # ===========================
    # EMPLOYES
    # ===========================

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        active INTEGER DEFAULT 1
    )
    """)

    # ===========================
    # REGLES FIXES
    # ===========================

    cur.execute("""
    CREATE TABLE IF NOT EXISTS rules(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee TEXT,
        rule_type TEXT,
        day TEXT,
        shift TEXT,
        value TEXT
    )
    """)

    # ===========================
    # DEMANDES DE LA SEMAINE
    # ===========================

    cur.execute("""
    CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        week INTEGER,
        employee TEXT,
        day TEXT,
        shift TEXT,
        request_type TEXT
    )
    """)

    # ===========================
    # PLANNINGS
    # ===========================

    cur.execute("""
    CREATE TABLE IF NOT EXISTS planning(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        week INTEGER,
        day TEXT,
        shift TEXT,
        employee TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_default_employees():

    employees = [
        "Kevin",
        "Fabien",
        "Neb",
        "Zino",
        "Mattheo",
        "Jennifer",
        "Stephane",
        "Mimi"
    ]

    conn = connect()
    cur = conn.cursor()

    for emp in employees:

        cur.execute("""
        INSERT OR IGNORE INTO employees(name)
        VALUES(?)
        """, (emp,))

    conn.commit()
    conn.close()


def get_employees():

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    SELECT name
    FROM employees
    WHERE active=1
    ORDER BY name
    """)

    employees = [x[0] for x in cur.fetchall()]

    conn.close()

    return employees
def add_employee(name):

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO employees(name)
    VALUES(?)
    """, (name,))

    conn.commit()
    conn.close()
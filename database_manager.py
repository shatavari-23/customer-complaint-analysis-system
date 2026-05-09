import os
import sqlite3

# The app expects a SQLite DB created under data/
DB_PATH = os.path.join("data", "complaints.db")


def _ensure_data_dir() -> None:
    os.makedirs("data", exist_ok=True)


def initialize_db() -> None:
    """Create the database + required tables.

    Current schema:
    - Complaints(id, customer_name, category_id, issue_detail, created_at)

    Other attributes (status/priority) may be provided by the CLI but are not
    persisted unless the schema is extended.
    """
    _ensure_data_dir()

    conn = sqlite3.connect(DB_PATH)
    try:
        # Create base table if it doesn't exist
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS Complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                category_id INTEGER NOT NULL,
                issue_detail TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )

        # Evolve schema for optional columns used by the CLI
        conn.execute("ALTER TABLE Complaints ADD COLUMN status TEXT")
    except sqlite3.OperationalError:
        # column probably already exists
        pass

    try:
        conn.execute("ALTER TABLE Complaints ADD COLUMN priority TEXT")
    except sqlite3.OperationalError:
        pass

        conn.commit()
    finally:
        conn.close()



def add_complaint(customer_name, category, complaint, status=None, priority=None):   
    """Insert a complaint row.

    Parameters match the CLI, but only (customer_name, category_id, issue_detail)
    exist in the DB schema right now.
    """
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute("""
INSERT INTO Complaints (
    customer_name,
    category_id,
    issue_detail,
    status,
    priority
)
VALUES (?, ?, ?, ?, ?)
""", (
    customer_name,
    int(category),
    complaint,
    status,
    priority
))
        
        conn.commit()
    finally:
        conn.close()

    print("\n✅ Complaint logged successfully!")


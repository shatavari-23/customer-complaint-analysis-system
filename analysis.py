import csv
import sqlite3

from database_manager import DB_PATH


def get_detailed_analysis() -> None:
    """Print category volume and top recurring issues."""
    conn = sqlite3.connect(DB_PATH)
    try:
        curr = conn.cursor()

        print("\n--- Volume by Category ---")
        curr.execute(
            """
            SELECT
                CASE Complaints.category_id
                    WHEN 1 THEN 'Billing'
                    WHEN 2 THEN 'Technical'
                    WHEN 3 THEN 'Shipping'
                    WHEN 4 THEN 'General'
                    ELSE CAST(Complaints.category_id AS TEXT)
                END AS category_name,
                COUNT(Complaints.id) AS issue_count
            FROM Complaints
            GROUP BY category_name
            ORDER BY issue_count DESC
            """
        )
        for category_name, issue_count in curr.fetchall():
            print(f"{category_name}: {issue_count} issues")

        print("\n--- Top Recurring Issue Queries ---")
        curr.execute(
            """
            SELECT issue_detail, COUNT(issue_detail) as frequency
            FROM Complaints
            GROUP BY issue_detail
            ORDER BY frequency DESC
            LIMIT 3
            """
        )
        for issue_detail, frequency in curr.fetchall():
            print(f"🔥 '{issue_detail}' appeared {frequency} times")
    finally:
        conn.close()


def _has_column(cursor, table: str, column: str) -> bool:
    cursor.execute(f"PRAGMA table_info({table})")
    cols = [row[1] for row in cursor.fetchall()]
    return column in cols


def complaints_by_priority() -> None:
    """Print complaint counts by priority.

    If the current DB schema doesn't include priority, prints a helpful message.
    """
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()

        if not _has_column(cursor, "Complaints", "priority"):
            print("\nPriority analysis not available: 'priority' column does not exist in Complaints table.")
            return

        cursor.execute(
            """
            SELECT priority, COUNT(*)
            FROM Complaints
            GROUP BY priority
            ORDER BY COUNT(*) DESC
            """
        )

        data = cursor.fetchall()
        print("\nComplaints by Priority:")
        for priority, count in data:
            print(f"{priority} : {count}")
    finally:
        conn.close()


def export_to_csv(output_path: str = "complaints_report.csv") -> None:
    """Export all complaints to CSV.

    Exports whatever columns exist in the Complaints table.
    """
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute("PRAGMA table_info(Complaints)")
        columns = [row[1] for row in cursor.fetchall()]

        cursor.execute(f"SELECT * FROM Complaints")
        data = cursor.fetchall()

        with open(output_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(data)

        print(f"CSV Report Exported Successfully to {output_path}")
    finally:
        conn.close()


if __name__ == "__main__":
    get_detailed_analysis()


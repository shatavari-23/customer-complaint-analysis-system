import sqlite3
import random

DB_PATH = 'data/complaints.db'

names = ["Aarav", "Priya", "Ishaan", "Ananya", "Vihaan", "Sanya", "Rahul", "Zoya", "Arjun", "Myra"]
issues = [
    "Delayed delivery for over a week",
    "App crashes when clicking checkout",
    "Charged twice for the same order",
    "Wrong item received in the package",
    "Coupon code not working at checkout",
    "Website is very slow on mobile",
    "Refund not processed after 10 days",
    "Cannot login to my account",
    "Damaged product delivered",
    "Support team not responding to emails"
]

def seed_large_data(count=50):
    conn = sqlite3.connect(DB_PATH)
    curr = conn.cursor()
    
    print(f"Generating {count} entries...")
    
    for _ in range(count):
        name = random.choice(names)
        category_id = random.randint(1, 4)
        issue = random.choice(issues)
        
        # Main.py collects status/priority; seed them too so priority analysis has data.
        status = random.choice(["Open", "Resolved"])
        priority = random.choice(["High", "Medium", "Low"])

        curr.execute(
            "INSERT INTO Complaints (customer_name, category_id, issue_detail, status, priority) VALUES (?, ?, ?, ?, ?)",
            (name, category_id, issue, status, priority),
        )

    
    conn.commit()
    conn.close()
    print("✅ Success! Database is now populated.")

if __name__ == "__main__":
    seed_large_data(50)
from database_manager import initialize_db, add_complaint
from analysis import get_detailed_analysis, complaints_by_priority, export_to_csv

def main():
    initialize_db()

    while True:
        print("\n--- CUSTOMER COMPLAINT SYSTEM ---")
        print("1. Log a New Complaint")
        print("2. View Analysis (Advanced Report)")
        print("3. View Priority Analysis")
        print("4. Export Report to CSV")
        print("5. Exit")

        choice = input("\nSelect an option (1-5): ")

        if choice == '1':
            name = input("Enter Customer Name: ")

            print("\nComplaint Categories:")
            print("1: Billing")
            print("2: Technical")
            print("3: Shipping")
            print("4: General")

            cat_id = input("Enter Category ID (1-4): ")

            issue = input("Describe the issue: ")

            status = input("Enter Status (Open/Resolved): ")

            priority = input("Enter Priority (High/Medium/Low): ")

            add_complaint(
                name,
                int(cat_id),
                issue,
                status,
                priority
            )

            print("\nComplaint Added Successfully!")

        elif choice == '2':
            get_detailed_analysis()

        elif choice == '3':
            complaints_by_priority()

        elif choice == '4':
            export_to_csv()

        elif choice == '5':
            print("Goodbye!")
            break

        else:
            print("Invalid Choice. Please select again.")

if __name__ == "__main__":
    main()
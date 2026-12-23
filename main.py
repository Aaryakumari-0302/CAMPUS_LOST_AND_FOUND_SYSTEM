
import os
import mysql.connector

# CONNECT TO MYSQL DATABASE
db_password = os.getenv("DB_PASSWORD")
if not db_password:
    raise RuntimeError("Set the DB_PASSWORD environment variable before running the program.")

db = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=db_password,
    database=os.getenv("DB_NAME", "campus_lost_found")
)

cursor = db.cursor(dictionary=True)

print("MySQL Database Connected Successfully!")

def show_menu():
    print("\n===== CAMPUS LOST AND FOUND SYSTEM =====")
    print("1. Report a Lost Item")
    print("2. Report a Found Item")
    print("3. View Lost Items")
    print("4. View Found Items")
    print("5. Search for an Item")
    print("6. Exit")

def report_item(table, heading, location_prompt):
    print(f"\n--- {heading} ---")

    name = input("Item name: ")
    description = input("Description: ")
    location = input(location_prompt)
    date = input("Date (DD/MM/YYYY): ")
    person = input("Your name: ")
    contact = input("Your contact information: ")

    query = f"""
        INSERT INTO {table}
        (name, description, location, date, person, contact)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (name, description, location, date, person, contact)

    cursor.execute(query, values)
    db.commit()

    print("\nItem reported successfully!")

def report_lost_item():
    report_item(
        "lost_items",
        "Report a Lost Item",
        "Location where it was lost: "
    )

def report_found_item():
    report_item(
        "found_items",
        "Report a Found Item",
        "Location where it was found: "
    )

def print_item(item, number, person_label):

    print(f"\nItem #{number}")
    print(f"  Name        : {item['name']}")
    print(f"  Description : {item['description']}")
    print(f"  Location    : {item['location']}")
    print(f"  Date        : {item['date']}")
    print(f"  {person_label}: {item['person']}")
    print(f"  Contact     : {item['contact']}")

def view_items(table, heading, person_label):

    print(f"\n--- {heading} ---")

    cursor.execute(f"SELECT * FROM {table}")
    items = cursor.fetchall()

    if len(items) == 0:
        print("No items have been reported yet.")

    else:
        for number, item in enumerate(items, start=1):
            print_item(item, number, person_label)

def view_lost_items():
    view_items("lost_items", "Lost Items", "Reported by")

def view_found_items():
    view_items("found_items", "Found Items", "Found by")

def search_item():

    print("\n--- Search for an Item ---")

    keyword = input("Enter the item name to search: ")

    match_count = 0

    for table, heading, person_label in [
        ("lost_items", "LOST", "Reported by"),
        ("found_items", "FOUND", "Found by")
    ]:

        query = f"""
            SELECT * FROM {table}
            WHERE name LIKE %s
        """

        cursor.execute(query, (f"%{keyword}%",))
        items = cursor.fetchall()

        print(f"\nMatching {heading} Items:")

        for item in items:
            match_count += 1
            print_item(item, match_count, person_label)

    if match_count == 0:
        print("No matching items were found.")

def main():

    running = True

    while running:

        show_menu()

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            report_lost_item()

        elif choice == "2":
            report_found_item()

        elif choice == "3":
            view_lost_items()

        elif choice == "4":
            view_found_items()

        elif choice == "5":
            search_item()

        elif choice == "6":
            print("\nThank you for using Campus Lost and Found System!")
            running = False

        else:
            print("Invalid choice. Please enter 1 to 6.")

# START PROGRAM
try:
    main()

except mysql.connector.Error as err:
    print("Database Error:", err)

finally:
    cursor.close()
    db.close()
    print("\nMySQL connection closed.")
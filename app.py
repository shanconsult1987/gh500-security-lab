
import sqlite3

def get_citizen_request(request_id):
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE requests (
            id INTEGER,
            citizen TEXT,
            category TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO requests VALUES (1, 'Rahul', 'Certificate')"
    )

    # Deliberately vulnerable SQL query for CodeQL demonstration
    query = f"SELECT * FROM requests WHERE id = {request_id}"

    cursor.execute(query)
    result = cursor.fetchall()

    sql = "SELECT id FROM users WHERE username='" + user + "' AND password='" + pass + "'"

    connection.close()
    return result

if __name__ == "__main__":
    print(get_citizen_request("1"))

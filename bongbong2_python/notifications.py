import json
import pyodbc

def get_all_notifications():
    with open('dbinfo.json', 'r') as fp:
        credential = json.load(fp)

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        f"DATABASE={credential['database']};"
        f"UID={credential['id']};"
        f"PWD={credential['password']};"
    )

    cursor = conn.cursor()

    # Query all rows
    cursor.execute("SELECT * FROM dbo.notifications")

    # Fetch all results
    rows = cursor.fetchall()

    # Print results row by row
    notifications = []
    for row in rows:        
        notifications.append(
        {
            "id": row[0],
            "name": row[1],
            "sensitivity": row[2],
            "description": row[3],
            "user_key": row[4]
        })
        
    conn.close()

    return notifications

def add_notifications(user_key, notification):
    with open('dbinfo.json', 'r', encoding='utf8') as fp:
        credential = json.load(fp)

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        f"DATABASE={credential['database']};"
        f"UID={credential['id']};"
        f"PWD={credential['password']};"
    )

    cursor = conn.cursor()

    # Query all rows
    query = f"INSERT INTO dbo.notifications values ({notification['id']}, '{notification['date']}', '{notification['reason']}', '{notification['image']}', '{user_key}' ) "
    print(query)
    cursor.execute(query)

    conn.commit()
    conn.close()

def get_notifications(user_key):
    with open('dbinfo.json', 'r', encoding='utf8') as fp:
        credential = json.load(fp)

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        f"DATABASE={credential['database']};"
        f"UID={credential['id']};"
        f"PWD={credential['password']};"
    )

    cursor = conn.cursor()

    # Query all rows
    query = f"SELECT * FROM dbo.notifications where user_key='"+user_key+"'"
    print(query)
    cursor.execute(query)

    # Fetch all results
    rows = cursor.fetchall()

    # Print results row by row
    notifications = []
    for row in rows:        
        notifications.append(
        {
            "id": row[0],
            "date": row[1],
            "reason": row[2],
            "image": row[3]
        })
        
    conn.close()

    return notifications

def delete_notifications(id):
    with open('dbinfo.json', 'r', encoding='utf8') as fp:
        credential = json.load(fp)

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        f"DATABASE={credential['database']};"
        f"UID={credential['id']};"
        f"PWD={credential['password']};"
    )

    cursor = conn.cursor()

    # Query all rows
    cursor.execute(f"DELETE FROM dbo.notifications where id='{id}'")

    conn.commit()
        
    conn.close()
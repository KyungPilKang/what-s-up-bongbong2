import json
import pyodbc

def get_all_alarms():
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

    cursor.execute("SELECT * FROM dbo.alarms")

    rows = cursor.fetchall()

    alarms = []
    for row in rows:        
        alarms.append(
        {
            "id": row[0],
            "name": row[1],
            "sensitivity": row[2],
            "description": row[3],
            "user_key": row[4]
        })
        
    conn.close()

    return alarms

def add_alarms(user_key, device):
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

    query = f"INSERT INTO dbo.alarms values ({device['id']}, '{device['name']}', '{device['sensitivity']}', '{device['description']}', '{user_key}' ) "
    print(query)
    cursor.execute(query)

    conn.commit()
    conn.close()

def get_alarms(user_key):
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

    query = f"SELECT * FROM dbo.alarms where user_key='"+user_key+"'"
    print(query)
    cursor.execute(query)

    rows = cursor.fetchall()

    alarms = []
    for row in rows:        
        alarms.append(
        {
            "id": row[0],
            "name": row[1],
            "sensitivity": row[2],
            "description": row[3]
        })
        
    conn.close()

    return alarms

def update_alarms(id, name, description, sensitivity):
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

    cursor.execute(f"UPDATE dbo.alarms set name='{name}', description='{description}', sensitivity='{sensitivity}' where id='{id}'")

    conn.commit()
        
    conn.close()

def delete_alarms(id):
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

    cursor.execute(f"DELETE FROM dbo.alarms where id='{id}'")

    conn.commit()
        
    conn.close()
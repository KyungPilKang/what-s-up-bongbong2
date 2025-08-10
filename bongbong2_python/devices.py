import json
import pyodbc

def get_all_devices():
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

    cursor.execute("SELECT * FROM dbo.devices")

    rows = cursor.fetchall()

    devices = []
    for row in rows:        
        devices.append(
        {
            "id": row[0],
            "name": row[1],
            "url": row[2],
            "status": row[3],
            "roi": {"left": row[4], "top": row[5], "right": row[6], "bottom": row[7]},
            "user_key": row[8]
        })
        
    conn.close()

    return devices

def add_devices(user_key, device):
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

    query = f"INSERT INTO dbo.devices values ({device['id']}, '{device['name']}', '{device['url']}', '{device['status']}', '{device['roi']['left']}', '{device['roi']['top']}', '{device['roi']['right']}', '{device['roi']['bottom']}', '{user_key}' ) "
    print(query)
    cursor.execute(query)

    conn.commit()
    conn.close()

def get_devices(user_key):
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

    cursor.execute(f"SELECT * FROM dbo.devices where user_key='"+user_key+"'")

    rows = cursor.fetchall()

    devices = []
    for row in rows:        
        devices.append(
        {
            "id": row[0],
            "name": row[1],
            "url": row[2],
            "status": row[3],
            "roi": {"left": row[4], "top": row[5], "right": row[6], "bottom": row[7]}
        })
        
    conn.close()

    return devices

def update_devices(id, name, url, roi):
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

    cursor.execute(f"UPDATE dbo.devices set name='{name}', url='{url}', roi_left='{roi['left']}', roi_top='{roi['top']}', roi_right='{roi['right']}', roi_bottom='{roi['bottom']}' where id='{id}'")

    conn.commit()
        
    conn.close()

def delete_devices(id):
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

    cursor.execute(f"DELETE FROM dbo.devices where id='{id}'")

    conn.commit()
        
    conn.close()


devices = get_all_devices()
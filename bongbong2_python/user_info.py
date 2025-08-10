import json
import pyodbc

def get_slack_url(user_key):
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
    cursor.execute(f"SELECT * FROM dbo.user_info where user_key = '{user_key}'")

    # Fetch all results
    row = cursor.fetchone()
    slack_url = row[4]
        
    conn.close()

    return slack_url

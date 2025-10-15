import psycopg2
import json

def read_data():
    conn = psycopg2.connect(
        host="localhost",
        database="postgredb", 
        user="postgres"
    )
    cur = conn.cursor()
    
    # Read all data
    cur.execute("SELECT id, data FROM accounts")
    rows = cur.fetchall()
    
    print("📋 All data in accounts table:")
    for row in rows:
        print(f"ID: {row[0]}")
        print(f"Data: {json.dumps(row[1], indent=2)}")
        print("-" * 40)
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    read_data()
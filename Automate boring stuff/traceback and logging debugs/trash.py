import psycopg2
import json

def main():
    conn = None
    try:
        # Connect using Unix socket (no host/port)
        conn = psycopg2.connect(
            database="postgredb",
            user="postgres"
        )
        cur = conn.cursor()
        
        print("✅ Connected to PostgreSQL successfully!")
        
        # Sample JSON data to insert
        sample_data = [
            {"name": "Alice", "age": 30, "city": "Athens", "active": True},
            {"name": "Bob", "age": 25, "city": "Thessaloniki", "active": False},
            {"product": "laptop", "price": 1200, "brand": "Dell", "in_stock": True}
        ]
        
        # Insert each JSON object
        for item in sample_data:
            cur.execute(
                "INSERT INTO accounts (data) VALUES (%s)",
                (json.dumps(item),)
            )
            print(f"✅ Inserted: {item}")
        
        # Commit the changes
        conn.commit()
        
        # Read back the data to verify
        print("\n📊 Reading back inserted data:")
        cur.execute("SELECT id, data FROM accounts ORDER BY id DESC LIMIT 3")
        rows = cur.fetchall()
        
        for row in rows:
            print(f"ID: {row[0]}, Data: {json.dumps(row[1], indent=2)}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()
            print("\n✅ Database connection closed.")

if __name__ == "__main__":
    main()
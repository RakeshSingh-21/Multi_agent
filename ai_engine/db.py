import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="ai_project"
    )

def init_db():
    # Step 1: connect WITHOUT DB
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )
    cursor = conn.cursor()

    # Step 2: create DB
    cursor.execute("CREATE DATABASE IF NOT EXISTS ai_project")
    cursor.close()
    conn.close()

    # Step 3: connect WITH DB
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="ai_project"
    )
    cursor = conn.cursor()

    # Step 4: create table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_message TEXT,
        response_tokens INT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("✅ DB + Table Ready")

def save_chat(user_msg, ai_msg):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        tokens = len(ai_msg.split())   # or len(ai_msg)

        cursor.execute("""
            INSERT INTO chat_history (user_message, response_tokens)
            VALUES (%s, %s)
        """, (user_msg, tokens))

        conn.commit()
        print(f"✅ Saved with {tokens} tokens")

    except Exception as e:
        print("❌ DB ERROR:", e)

    finally:
        cursor.close()
        conn.close()


def get_chat_data():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, response_tokens
    FROM chat_history
    ORDER BY id DESC
    LIMIT 20
    """)

    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    
    
    return rows


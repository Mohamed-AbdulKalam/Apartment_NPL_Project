import sqlite3

def init_db():
    conn = sqlite3.connect("chatbot.db")
    c = conn.cursor()
    
    # Table for requests
    c.execute('''CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    phone TEXT,
                    request_type TEXT,
                    details TEXT
                )''')
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()

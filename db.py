import mysql.connector

def connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="booktoscrape_new"
    )

def create_tables():
    conn = connection()
    cur = conn.cursor()
    # Create table if it doesn't exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INT AUTO_INCREMENT PRIMARY KEY,
            product_link TEXT,
            image_url TEXT,
            price VARCHAR(50)
        )
    """)
    conn.commit()
    cur.close()
    conn.close()

def insert_books(book_list):
    conn = connection()
    cur = conn.cursor()
    
    # SQL Query
    sql = "INSERT INTO books (product_link, image_url, price) VALUES (%s, %s, %s)"
    
    values = [(b['product_link'], b['image_url'], b['price']) for b in book_list]
    
    cur.executemany(sql, values)
    
    conn.commit()
    print(f"{cur.rowcount} records inserted successfully!")
    
    cur.close()
    conn.close()
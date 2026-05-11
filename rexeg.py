import re
import db
import csv

with open('book.html', 'r', encoding='utf-8') as f:
    html = f.read()

book_sections = re.findall(r'<article class="product_pod">(.*?)</article>', html, re.DOTALL)
  
base_url = "https://books.toscrape.com/"
all_books = []

for section in book_sections:

    link = re.findall(r'href="(.*?)"', section)[0]
    img = re.findall(r'src="(.*?)"', section)[0]
    price = re.findall(r'£[\d.]+', section)[0]
    
    product_url = base_url + link
    product_imgurl = base_url + img
    
    print(f"{price:<10} {product_url:<10} | {product_imgurl}")
    
    all_books.append({
        "product_link": product_url, 
        "image_url": product_imgurl,
        "price": price
    })

print(f"\nTotal {len(all_books)} books scraped.")

with open("scraped_books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["product_link", "image_url", "price"])
    writer.writeheader()
    writer.writerows(all_books)

# Database save
try:
    print("Database connecting...")
    db.create_tables()
    db.insert_books(all_books)
    
except Exception as e:
    print(f"Database Error: {e}")

print("\nDone.................")
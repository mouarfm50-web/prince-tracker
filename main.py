import pandas as pd
import requests
from bs4 import BeautifulSoup
import time
import random
import re  # مكتبة استخراج الأرقام بذكاء

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
}

all_data = []

for page in range(1, 4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    print(f"🔍 Scraping page {page}...")

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            products = soup.find_all("article", class_="product_pod")

            for product in products:
                title = product.h3.a["title"]
                price_text = product.find("p", class_="price_color").text
                
                # Bulletproof price extraction: extract only digits and the dot
                price_match = re.search(r'[\d\.]+', price_text)
                clean_price = float(price_match.group()) if price_match else 0.0

                all_data.append({"Product Name": title, "Price": clean_price})

            time.sleep(random.uniform(1, 2))
        else:
            print(f"❌ Failed to reach page {page}. Status code: {response.status_code}")
            break

    except requests.exceptions.RequestException as e:
        print(f"❌ Network error on page {page}: {e}")
        break

if all_data:
    df = pd.DataFrame(all_data)
    df.to_csv("products_prices.csv", index=False, encoding="utf-8-sig")
    
    print("\n🎉 Success!")
    print(f"📊 Total scraped: {len(all_data)} products across 3 pages, saved to 'products_prices.csv'")
    
    average_price = df["Price"].mean()
    print(f"💰 Average Products Price: £{average_price:.2f}")
else:
    print("❌ No data collected.")
import json
import requests
from bs4 import BeautifulSoup

URL = "https://murubbixpanel.com"

def calculate_price(base_price):
    if base_price <= 10:
        return base_price + 20
    elif 10 < base_price < 200:
        return base_price + 30
    elif 200 <= base_price < 400:
        return base_price + 50
    elif 400 <= base_price < 1200:
        return base_price + 100
    else:
        return base_price + 150

def scrape():
    fallback_items = [
        {"name": "FREEFIRE LIKE", "category": "Popular Item", "base": 10, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "FF GUILD GLORY", "category": "Popular Item", "base": 130, "img": "https://murubbixpanel.com", "status": "Updating"},
        {"name": "Rezzx Android + IOS", "category": "Non Root Panel", "base": 20, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "DRIP WIRE ANDROID + IOS", "category": "Non Root Panel", "base": 40, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "Br Android ApkMod", "category": "Non Root Panel", "base": 50, "img": "https://murubbixpanel.com", "status": "Updating"},
        {"name": "XREG ANDROID + IOS", "category": "Non Root Panel", "base": 15, "img": "https://murubbixpanel.com", "status": "Updating"},
        {"name": "CRACK MASTER ROOT", "category": "Root Panel", "base": 90, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "Dolphin Plus", "category": "Root Panel", "base": 500, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "BrMod Root Android", "category": "Root Panel", "base": 70, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "NEXORA EXTERNAL", "category": "IOS Panel", "base": 50, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "XII Team IOS", "category": "IOS Panel", "base": 400, "img": "https://murubbixpanel.com", "status": "Available"},
        {"name": "IPHONE CERTIFICATE", "category": "IOS Panel", "base": 800, "img": "https://murubbixpanel.com", "status": "Available"}
    ]

    products = []
    for item in fallback_items:
        products.append({
            "name": item["name"],
            "category": item["category"],
            "price": calculate_price(item["base"]),
            "img": item["img"],
            "status": item["status"]
        })

    with open("products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    scrape()

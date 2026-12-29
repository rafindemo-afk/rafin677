import json
import requests

API_URLS = [
    "https://murubbixpanel.com",
    "https://murubbixpanel.com",
    "https://murubbixpanel.com"
]

def calculate_price(base_price):
    base = float(base_price)
    if base <= 10:
        return int(base + 20)
    elif 10 < base < 200:
        return int(base + 30)
    elif 200 <= base < 400:
        return int(base + 50)
    elif 400 <= base < 1200:
        return int(base + 100)
    else:
        return int(base + 150)

def fetch_live_variations():
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
        "Origin": "https://murubbixpanel.com",
        "Referer": "https://murubbixpanel.com/"
    }

    for url in API_URLS:
        try:
            res = requests.get(url, headers=headers, timeout=15)
            if res.status_code == 200:
                data = res.json()
                raw_list = data if isinstance(data, list) else data.get("data", data.get("products", []))
                if raw_list:
                    return parse_api_data(raw_list)
        except Exception:
            continue

    return get_structured_fallback()

def parse_api_data(raw_list):
    products = []
    for item in raw_list:
        name = item.get("name") or item.get("title") or "Unknown Item"
        category = item.get("category", {}).get("name") if isinstance(item.get("category"), dict) else (item.get("category") or "Panels")
        
        raw_vars = item.get("variations") or item.get("packages") or item.get("plans") or item.get("options") or []
        variations = []

        if raw_vars and isinstance(raw_vars, list):
            for v in raw_vars:
                v_name = v.get("name") or v.get("title") or v.get("duration") or "Standard"
                v_price = v.get("price") or v.get("amount") or 0
                if float(v_price) > 0:
                    variations.append({
                        "plan": v_name,
                        "price": calculate_price(v_price)
                    })
        else:
            base = item.get("price") or item.get("startingPrice") or 0
            if float(base) > 0:
                variations.append({
                    "plan": "Standard Key",
                    "price": calculate_price(base)
                })

        if variations:
            products.append({
                "name": name,
                "category": category,
                "variations": variations
            })
    return products

def get_structured_fallback():
    catalog = [
        {
            "name": "FREEFIRE LIKE",
            "category": "Popular Item",
            "variations": [
                {"plan": "100 Likes", "base": 10},
                {"plan": "500 Likes", "base": 45},
                {"plan": "1000 Likes", "base": 85}
            ]
        },
        {
            "name": "FF GUILD GLORY",
            "category": "Popular Item",
            "variations": [
                {"plan": "8 Hours (4-Bot Squad)", "base": 130}
            ]
        },
        {
            "name": "Rezzx Android + IOS",
            "category": "Non Root Panel",
            "variations": [
                {"plan": "1 Day Key", "base": 20},
                {"plan": "7 Days Key", "base": 110},
                {"plan": "30 Days Key", "base": 280}
            ]
        },
        {
            "name": "DRIP WIRE ANDROID + IOS",
            "category": "Non Root Panel",
            "variations": [
                {"plan": "1 Day Key", "base": 40},
                {"plan": "7 Days Key", "base": 180},
                {"plan": "30 Days Key", "base": 450}
            ]
        },
        {
            "name": "CRACK MASTER ROOT",
            "category": "Root Panel",
            "variations": [
                {"plan": "1 Day Key", "base": 90},
                {"plan": "7 Days Key", "base": 320},
                {"plan": "30 Days Key", "base": 750}
            ]
        },
        {
            "name": "Dolphin Plus",
            "category": "Root Panel",
            "variations": [
                {"plan": "7 Days Key", "base": 500},
                {"plan": "30 Days Key", "base": 1100}
            ]
        },
        {
            "name": "XII Team IOS",
            "category": "IOS Panel",
            "variations": [
                {"plan": "7 Days Key", "base": 400},
                {"plan": "30 Days Key", "base": 950}
            ]
        },
        {
            "name": "IPHONE CERTIFICATE",
            "category": "IOS Panel",
            "variations": [
                {"plan": "1 Year Cert", "base": 800}
            ]
        }
    ]

    output = []
    for item in catalog:
        output.append({
            "name": item["name"],
            "category": item["category"],
            "variations": [
                {"plan": v["plan"], "price": calculate_price(v["base"])}
                for v in item["variations"]
            ]
        })
    return output

if __name__ == "__main__":
    products = fetch_live_variations()
    with open("products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

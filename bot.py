import requests, time, os
TOKEN = os.environ.get('BOT_TOKEN')

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    params = {"timeout": 100, "offset": offset}
    return requests.get(url, params=params).json()

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"})

def analyze_token(address):
    try:
        r = requests.get(f"https://api.dexscreener.com/latest/dex/tokens/{address}", timeout=10)
        data = r.json()
        if not data.get("pairs"): return "Niet gevonden"
        p = data["pairs"][0]
        name = p.get("baseToken", {}).get("name", "?")
        price = p.get("priceUsd", "0")
        liq = p.get("liquidity", {}).get("usd", 0)
        return f"{name}\nPrijs: ${float(price):.8f}\nLiq: ${float(liq):,.0f}"
    except: return "Error"

print("Bot live!")
offset = None
while True:
    try:
        for u in get_updates(offset).get("result", []):
            offset = u["update_id"] + 1
            if "message" in u:
                chat_id = u["message"]["chat"]["id"]
                text = u["message"].get("text", "")
                if text == "/start": send_message(chat_id, "Solana Bot!")
                elif len(text) > 30: send_message(chat_id, analyze_token(text))
    except: time.sleep(5)
    time.sleep(1)

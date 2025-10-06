import requests
import time
from bs4 import BeautifulSoup
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
URL = "https://visa.vfsglobal.com/tur/en/nld/login"  # Hollanda vize sitesi

def check_appointment():
    try:
        response = requests.get(URL, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        if "no appointment" in soup.text.lower():
            print("Henüz randevu yok...")
        else:
            message = "🇳🇱 Yeni Hollanda vize randevusu açıldı! Hemen kontrol et 👉 " + URL
            requests.get(
                f"https://api.telegram.org/bot{8473648997:AAHySuCpTqeGaKMDGKmEOAbgI-9SpWR6EdY}/sendMessage",
                params={"chat_id": CHAT_ID, "text": message},
            )
            print("Bildirim gönderildi!")
    except Exception as e:
        print("Hata:", e)

while True:
    check_appointment()
    time.sleep(60)

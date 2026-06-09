import time
import requests

# ==================== AYARLAR ====================
TOKEN = "8835436369:AAH-xU1QoAInCh_BsJusoZX0AbKUr31LeUQ"
CHAT_ID = "-1003795596175"  # Artık tamamen senin VIP Kanalına bağlı!

# Küçük coinlerin sert hareketlerini yakalamak için ideal yüzde
ALARM_YUZDESI = 1.5

# Büyük Canavarlar + Küçük Girişimci Coinleri (Toplam 10 Coin)
TAKIP_LISTESI = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "AVAXUSDT",  # Büyükler
    "PEPEUSDT", "SHIBUSDT", "DOGEUSDT", "FLOKIUSDT", "GALAUSDT" # Küçük ve Hareketliler
]
# =================================================

def telegram_mesaj_gonder(mesaj):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": mesaj, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Telegram hatası: {e}")

def binance_fiyat_cek(coin):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={coin}"
    try:
        cevap = requests.get(url).json()
        return float(cevap['price'])
    except Exception as e:
        return None

def main():
    print("--------------------------------------------------")
    print("🚀 CryptoRadar GİRİŞİMCİ VIP SİNYAL MOTORU AKTİF! 🚀")
    print(f"Takip Edilen Toplam Coin Sayısı: {len(TAKIP_LISTESI)}")
    print(f"Hedef Kanal ID: {CHAT_ID}")
    print("--------------------------------------------------")
    
    telegram_mesaj_gonder("🔥 **CryptoRadar Girişimci VIP Motoru Başlatıldı!**\n\nBüyük coinlerin yanında PEPE, SHIB, FLOKI gibi küçük ve yüksek kazanç potansiyeli olan coinler de 7/24 takibe alındı Faruk!")
    
    eski_fiyatlar = {}
    for coin in TAKIP_LISTESI:
        fiyat = binance_fiyat_cek(coin)
        if fiyat:
            eski_fiyatlar[coin] = fiyat
            print(f"[{coin}] Başlangıç Fiyatı Kaydedildi: ${fiyat}")
    
    while True:
        for coin in TAKIP_LISTESI:
            current_price = binance_fiyat_cek(coin)
            
            if current_price and coin in eski_fiyatlar:
                eski_fiyat = eski_fiyatlar[coin]
                degisim_orani = ((current_price - eski_fiyat) / eski_fiyat) * 100
                
                # Bilgisayar ekranında anlık takip durumunu gösterir
                print(f"Tarama: {coin} | Fiyat: {current_price} | Değişim: %{degisim_orani:.2f}")
                
                if abs(degisim_orani) >= ALARM_YUZDESI:
                    yon_emojisi = "🚀 PUMP (YÜKSELİŞ)" if degisim_orani > 0 else "💥 DUMP (DÜŞÜŞ)"
                    alarm_rengi = "🟢" if degisim_orani > 0 else "🔴"
                    
                    mesaj = f"{alarm_rengi} **VIP GİRİŞİMCİ SINYAL: {coin}** {alarm_rengi}\n\n" \
                            f"⚡ Küçük Kripto Girişimcileri İçin Fırsat Alarmı!\n\n" \
                            f"**Hareket Yönü:** {yon_emojisi}\n" \
                            f"**Önceki Fiyat:** {eski_fiyat}\n" \
                            f"**Güncel Fiyat:** {current_price}\n" \
                            f"**Değişim Oranı:** % {degisim_orani:.2f}\n\n" \
                            f"🎯 _Küçük parayla büyük fırsat kollayanlar için anlık üretilmiştir._"
                    
                    telegram_mesaj_gonder(mesaj)
                    eski_fiyatlar[coin] = current_price 
                    
        time.sleep(10)

if __name__ == "__main__":
    main()
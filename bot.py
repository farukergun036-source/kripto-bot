import os
import subprocess
import sys

# Kütüphane eksikse sunucunun kendi kendine otomatik indirmesini sağlayan sistem
try:
    import telebot
except ImportError:
    print("Telebot kütüphanesi eksik, otomatik yükleniyor...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyTelegramBotAPI"])
    import telebot

from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

# Senin gerçek tokenin Faruk
API_TOKEN = '8835436369:AAH-xU1QoAInCh_BsJusoZX0AbKUr31LeUQ' 

bot = telebot.TeleBot(API_TOKEN)

# Render'ın port hatası vermemesi için sahte web sunucusu
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'CryptoRadar Aktif!')

def run_web_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    server.serve_forever()

if __name__ == '__main__':
    # Web sunucusunu arka planda başlatıyoruz
    threading.Thread(target=run_web_server, daemon=True).start()
    
    print("CryptoRadar VIP Motoru başarıyla tetiklendi...")
    bot.infinity_polling()
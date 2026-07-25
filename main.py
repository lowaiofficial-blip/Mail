import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Replit Secrets'tan bilgileri otomatik çekiyoruz
GMAIL_USER = os.environ.get('GMAIL_USER')
GMAIL_PASS = os.environ.get('GMAIL_PASS')

# Alıcı adresi (Arkadaşının e-postası)
ALICI_MAIL = "ucmaster40@gmail.com"

msg = MIMEMultipart('alternative')
msg['Subject'] = "⚠️ LowAI Sistemi Devreye Girdi!"
msg['From'] = f"LowAI Engine <{GMAIL_USER}>"
msg['To'] = ALICI_MAIL

html_icerik = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    body {
      background-color: #0f0f0f;
      color: #ffffff;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      margin: 0;
      padding: 20px;
    }
    .container {
      max-width: 520px;
      margin: 0 auto;
      background-color: #181818;
      border-radius: 16px;
      padding: 32px;
      border: 1px solid #282828;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7);
    }
    .badge {
      display: inline-block;
      background-color: #222222;
      color: #00ff88;
      padding: 6px 14px;
      border-radius: 20px;
      font-size: 12px;
      font-weight: bold;
      letter-spacing: 1px;
      margin-bottom: 20px;
      border: 1px solid #00ff88;
    }
    h1 {
      font-size: 26px;
      margin-bottom: 12px;
      color: #ffffff;
    }
    p {
      color: #a0a0a0;
      font-size: 15px;
      line-height: 1.6;
    }
    .highlight {
      color: #ffffff;
      font-weight: bold;
    }
    .button-wrapper {
      margin-top: 32px;
      margin-bottom: 32px;
      text-align: center;
    }
    .button {
      display: inline-block;
      background-color: #00ff88;
      color: #000000;
      padding: 14px 32px;
      border-radius: 30px;
      text-decoration: none;
      font-weight: 700;
      font-size: 15px;
    }
    .footer {
      font-size: 12px;
      color: #555555;
      text-align: center;
      margin-top: 32px;
      border-top: 1px solid #222222;
      padding-top: 20px;
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="badge">PROJECT: LOWAI</div>
    <h1>Yeni Bir Zeka Doğuyor...</h1>
    <p>Selam,</p>
    <p>Sıradan yapay zekaları ve yüksek beklentileri unut. Karşında tamamen farklı bir algoritma var: <span class="highlight">LowAI</span>.</p>
    <p>Sistem şu an kapalı kapılar arkasında test ediliyor ve ilk erişim hakkı kazanan kişilerden biri sensin.</p>
    
    <div class="button-wrapper">
      <a href="https://replit.com" class="button">LowAI Projesini İncele</a>
    </div>

    <div class="footer">
      © 2026 LowAI Core Labs. Bu e-posta otomatik oluşturulmuştur.
    </div>
  </div>
</body>
</html>
"""

msg.attach(MIMEText(html_icerik, 'html'))

try:
    print("Gmail sunucusuna bağlanılıyor...")
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    server.login(GMAIL_USER, GMAIL_PASS)
    
    print("LowAI duyuru e-postası gönderiliyor...")
    server.sendmail(GMAIL_USER, ALICI_MAIL, msg.as_string())
    server.quit()
    
    print("🔥 E-posta başarıyla gönderildi! LowAI göreve hazır.")

except Exception as e:
    print(f"❌ Bir hata oluştu: {e}")
